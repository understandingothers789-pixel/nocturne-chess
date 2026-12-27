"""Legal SAN and single-game PGN interchange with recursive variations."""

from __future__ import annotations

from dataclasses import dataclass, field
import re

from .board import Board, KING, PAWN, PIECE_CHARS, START_FEN, Move, square_name


_PGN_RESULT = r"(?:1-0|0-1|1/2-1/2|\*)"
_PGN_TERMINATION = re.compile(rf"{_PGN_RESULT}(?=$|[\s{{;\[])")
PGN_EVALUATION = re.compile(r"\[%eval\s+(#[+-]?\d{1,9}|[+-]?\d{0,10}\.\d{1,6}|[+-]?\d{1,10}\.?)(?:,\s*(\d{1,9}))?\s*\]")
PGN_SEARCH_FIELDS = (
    ("nodes", "nodes", re.compile(r"\[%nodes\s+(\d{1,20})\s*\]"), 0),
    ("multipv", "search_multipv", re.compile(r"\[%multipv\s+(\d{1,9})\s*\]"), 1),
)
_COMPACT_SAN = (
    r"(?:[O0]-[O0](?:-[O0])?|[KQRBN][a-h]??[1-8]??x?[a-h][1-8]"
    r"|(?:[a-h]x)?[a-h](?:[2-7]|[18]=?[QRBN]))[+#]?[!?]{0,2}"
)
_COMPACT_FULLMOVE = re.compile(
    rf"(?P<number>[1-9]\d{{0,4}})\.\s*(?P<white>{_COMPACT_SAN})"
    rf"(?:\s*(?:(?P=number)\.\.\.\s*)?(?P<black>{_COMPACT_SAN}))?"
    rf"\s*(?=[1-9]\d{{0,4}}\.|{_PGN_RESULT}|\Z)"
)
_COMPACT_HEADERS = re.compile(r"(?:\[[^\r\n]+\][ \t]*\r?\n\s*)*")


def _expand_compact_pgn(text: str) -> str | None:
    """Recover numbered, unannotated SAN pasted without move separators."""
    text = text.strip()
    fullmoves = []
    joined = False
    headers = _COMPACT_HEADERS.match(text)
    cursor = headers.end()
    while match := _COMPACT_FULLMOVE.match(text, cursor):
        number, white, black = match.groups()
        if int(number) != len(fullmoves) + 1:
            return None
        if black is not None:
            joined |= match.end("white") == match.start("black")
        fullmoves.append(f"{number}. {white}" + (f" {black}" if black else ""))
        cursor = match.end()
        if black is None:
            break
    result = text[cursor:]
    if joined and (not result or re.fullmatch(_PGN_RESULT, result)):
        return headers[0] + " ".join([*fullmoves, result or "*"])
    return None


def san(board: Board, move: Move, legal: list[Move] | None = None) -> str:
    if hasattr(board, "native"):
        from .rules import native

        return board.native.san(native(move))
    legal = list(board.legal_moves()) if legal is None else legal
    if move not in legal:
        raise ValueError(f"Cannot format illegal move {move.uci()}")
    piece = abs(board.cells[move.from_sq])
    capture = board.is_capture(move)
    if piece == KING and abs(move.to_sq - move.from_sq) == 2:
        text = "O-O" if move.to_sq > move.from_sq else "O-O-O"
    else:
        text = "" if piece == PAWN else PIECE_CHARS[piece]
        if piece != PAWN:
            others = [
                m
                for m in legal
                if m != move and m.to_sq == move.to_sq and abs(board.cells[m.from_sq]) == piece
            ]
            if others:
                if all((m.from_sq & 7) != (move.from_sq & 7) for m in others):
                    text += square_name(move.from_sq)[0]
                elif all((m.from_sq >> 4) != (move.from_sq >> 4) for m in others):
                    text += square_name(move.from_sq)[1]
                else:
                    text += square_name(move.from_sq)
        elif capture:
            text += square_name(move.from_sq)[0]
        text += ("x" if capture else "") + square_name(move.to_sq)
        if move.promotion:
            text += "=" + PIECE_CHARS[move.promotion]
    board.push(move)
    try:
        if board.in_check():
            text += "+" if any(board.legal_moves()) else "#"
    finally:
        board.pop()
    return text


def _normalized_san(text: str) -> str:
    return re.sub(r"[+#?!]+$", "", text.strip().replace("0", "O"))


def pgn_clock(comment: str, *, elapsed=False) -> tuple[float, str] | None:
    """Read a PGN clock or elapsed move time, with its original display text."""
    tag = "emt" if elapsed else "clk"
    match = re.search(rf"\[%{tag}\s+((?:\d+:)?\d{{1,2}}:\d{{1,2}}(?:\.\d+)?)\s*\]", comment)
    if not match:
        return None
    value = match.group(1)
    fields = value.split(":")
    try:
        seconds = float(fields[-1]) + 60 * int(fields[-2])
        if len(fields) == 3:
            seconds += 3600 * int(fields[0])
    except ValueError:
        return None
    if seconds < 0 or float(fields[-1]) >= 60 or (len(fields) == 3 and int(fields[1]) >= 60):
        return None
    return seconds, value


def parse_san(board: Board, text: str) -> Move:
    if hasattr(board, "native"):
        from .rules import wrapped

        return wrapped(board.native.parse_san(text))
    normalized = _normalized_san(text)
    legal = list(board.legal_moves())
    found = [m for m in legal if _normalized_san(san(board, m, legal)) == normalized]
    if len(found) != 1:
        raise ValueError(f"Illegal or ambiguous SAN: {text!r}")
    return found[0]


@dataclass(slots=True)
class PgnGame:
    headers: dict[str, str] = field(default_factory=dict)
    initial_fen: str = START_FEN
    moves: list[Move] = field(default_factory=list)
    result: str = "*"
    edges: list[tuple[int, Move]] = field(default_factory=list)
    annotations: dict[int, dict] = field(default_factory=dict)


def _separate_pgn_games(text):
    """Validate the structure and separate games at top-level result markers."""
    text = re.sub(r"(?m)^%[^\n]*", "", text.lstrip("\ufeff"))
    depth, brace, quoted, line_comment, escaped = 0, False, False, False, False
    sections = []
    start = result_end = 0
    for index, char in enumerate(text):
        if line_comment:
            if char == "\n":
                line_comment = False
        elif brace:
            if char == "}":
                brace = False
        elif quoted:
            if char == '"' and not escaped:
                quoted = False
            escaped = char == "\\" and not escaped
        elif char == '"':
            quoted = True
        elif char == ";":
            line_comment = True
        elif char == "{":
            brace = True
        elif char == "}":
            raise ValueError("Unmatched PGN comment")
        else:
            if index < result_end or char.isspace():
                continue
            if result_end:
                sections.append(text[start:index])
                start, result_end = index, 0
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
                if depth < 0:
                    raise ValueError("Unmatched PGN variation")
            elif depth == 0 and char in "01*" and (index == 0 or text[index - 1] in ")}"
                                                   or text[index - 1].isspace()):
                if result := _PGN_TERMINATION.match(text, index):
                    result_end = result.end()
    if depth or brace or quoted:
        raise ValueError("Unclosed PGN variation, comment or tag")
    sections.append(text[start:])
    return "\n\n".join(sections)


def read_pgn(text: str) -> PgnGame:
    return read_pgns(text, single=True)[0]


def read_pgns(text, *, single=False):
    import io
    import chess.pgn
    from .rules import wrapped

    if len(text) > 4_000_000:
        raise ValueError("PGN exceeds the 4 MB import limit")
    from .web_score import recover_article, recover_web_score

    annotated = recover_web_score(text) if "**" in text else None
    text = annotated or recover_article(text) or text
    text = _separate_pgn_games(text)
    stream = io.StringIO(text)
    games = []
    while True:
        start = stream.tell()
        source = chess.pgn.read_game(stream)
        if source is None:
            break
        if single and games:
            raise ValueError("Import one PGN game at a time")
        if source.errors:
            compact = _expand_compact_pgn(text[start:stream.tell()])
            if compact:
                source = chess.pgn.read_game(io.StringIO(compact))
        if source.errors:
            raise ValueError(str(source.errors[0]))
        if source.headers.get("Variant", "Standard").lower() not in (
            "standard",
            "chess",
            "chess960",
            "fischerandom",
        ):
            raise ValueError("Only standard chess and Chess960 are supported")
        board = source.board()
        result = PgnGame(
            {k: re.sub(r'\\([\\"])', r"\1", v) for k, v in source.headers.items()},
            board.fen(shredder=board.chess960, en_passant="fen"),
            result=source.headers.get("Result", "*"),
        )
        result.annotations[0] = {"comment": source.comment}
        stack = [(child, 0) for child in reversed(source.variations)]
        while stack:
            node, parent = stack.pop()
            result.edges.append((parent, wrapped(node.move)))
            index = len(result.edges)
            result.annotations[index] = {
                "comment": node.comment,
                "starting_comment": node.starting_comment,
                "nags": sorted(node.nags),
            }
            stack.extend((child, index) for child in reversed(node.variations))
            if len(result.edges) > 20_000:
                raise ValueError("PGN has too many moves")
        node = source
        while node.variations:
            node = node.variations[0]
            result.moves.append(wrapped(node.move))
        games.append(result)
        if len(games) > 1000:
            raise ValueError("PGN import is limited to 1000 games")
    if not games:
        raise ValueError("No PGN game found")
    return games


def write_pgn(game: PgnGame) -> str:
    import chess
    import chess.pgn
    import chess.engine
    from .rules import Board as RulesBoard, native

    source = chess.pgn.Game()
    board = RulesBoard(game.initial_fen).native
    source.setup(board)
    source.headers.update(game.headers)
    source.headers["Result"] = game.result
    nodes = [source]
    edges = game.edges or [(i, move) for i, move in enumerate(game.moves)]
    for parent, move in edges:
        if not 0 <= parent < len(nodes):
            raise ValueError("Invalid PGN variation parent")
        nodes.append(nodes[parent].add_variation(native(move)))
    for index, data in game.annotations.items():
        node = nodes[index]
        node.comment = data.get("comment", "")
        if index:
            node.starting_comment = data.get("starting_comment", "")
            node.nags.update(data.get("nags", []))
        analysis = data.get("analysis", {})
        value = data.get("evaluation")
        if value is not None:
            # Replace inherited tags as a group so search details always
            # describe the evaluation being exported.
            node.comment = PGN_EVALUATION.sub("", node.comment).strip()
            for _, _, pattern, _ in PGN_SEARCH_FIELDS:
                node.comment = pattern.sub("", node.comment).strip()
        if value is not None and analysis.get("bound", "exact") == "exact":
            if analysis.get("score_type") == "mate":
                score = chess.engine.Mate(analysis["white_value"])
            else:
                score = chess.engine.Cp(value)
            node.set_eval(chess.engine.PovScore(score, chess.WHITE), analysis.get("depth"))
            for tag, field, _, minimum in PGN_SEARCH_FIELDS:
                count = analysis.get(field)
                if type(count) is int and count >= minimum:
                    node.comment = f"{node.comment} [%{tag} {count}]".strip()

    class Exporter(chess.pgn.StringExporter):
        def visit_header(self, tagname, tagvalue):
            tagvalue = (
                tagvalue.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").replace("\r", " ")
            )
            super().visit_header(tagname, tagvalue)

    exporter = Exporter(headers=True, variations=True, comments=True, columns=100)
    return source.accept(exporter) + "\n"
