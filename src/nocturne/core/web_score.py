"""Recover annotated scores copied from pages that bold the main line."""

from html import unescape
import re

import chess
import chess.pgn

_NUMBER = re.compile(r"([1-9]\d{0,4})(\.\.\.|\.)\s*")
_SAN = re.compile(
    r"(?:O-O(?:-O)?|[KQRBN][a-h]??[1-8]??x?[a-h][1-8]"
    r"|(?:[a-h]x)?[a-h](?:[2-7]|[18]=?[QRBN]))[+#]?[!?]{0,2}"
)
_NAGS = {"!": 1, "?": 2, "!!": 3, "??": 4, "!?": 5, "?!": 6}
_RESULT = re.compile(r"1/2-1/2|1-0|0-1")
_METADATA = re.compile(
    r"(.+?)(\d{3,4})\s*\n(.+?)(\d{3,4})\s*\n(.+?)\*(\d+)\*\s*\n"
    r"(.+?)\s+–\s+([^\n]+)\n\*Annotated by (.+?)\*"
)


def recover_web_score(text):
    """Use explicit move numbers and the page's bold main-line boundaries."""
    text = re.sub(r"(?<=\d)[–−](?=\d)", "-", unescape(text).replace("…", "...")).strip()
    first = re.search(r"(?m)^\*\*\s*1\.\s*(?=" + _SAN.pattern + ")", text)
    if not first:
        return None
    game = chess.pgn.Game()
    prefix = text[:first.start()].strip()
    if metadata := _METADATA.fullmatch(prefix):
        from datetime import datetime

        white, white_elo, black, black_elo, event, round_, date, site, annotator = metadata.groups()
        game.headers.update(White=white, WhiteElo=white_elo, Black=black, BlackElo=black_elo,
                            Event=event, Round=round_, Site=site, Annotator=annotator)
        try:
            game.headers["Date"] = datetime.strptime(date, "%B %d, %Y").strftime("%Y.%m.%d")
        except ValueError:
            game.comment = date
    elif prefix:
        return None
    main = current = game
    board = game.board()
    bold = False
    start = cursor = first.start()
    trailing = ""
    move_count = 0

    def annotate(end):
        comment = " ".join(text[start:end].split()).replace("}", "")
        if comment:
            current.comment = " ".join(filter(None, (current.comment, comment)))

    while cursor < len(text):
        if text.startswith("**", cursor):
            annotate(cursor)
            bold = not bold
            if bold:
                current = main
                board = main.board()
            cursor += 2
            start = cursor
            continue
        if result := _RESULT.match(text, cursor):
            annotate(cursor)
            game.headers["Result"] = result[0]
            trailing = text[result.end():].strip().removesuffix("**").strip()
            break
        number = _NUMBER.match(text, cursor) if cursor == start or not text[cursor - 1].isdigit() else None
        parent = current
        target = board
        move_text = _SAN.match(text, number.end() if number else cursor)
        if not move_text:
            cursor += 1
            continue
        if number:
            ply = 2 * (int(number[1]) - 1) + (number[2] == "...")
            if ply < board.ply() and not bold:
                target = board.copy()
                while target.ply() > ply and parent.parent:
                    parent = parent.parent
                    target.pop()
            if target.ply() != ply:
                cursor += 1
                continue
        elif text[start:cursor].strip() or board.turn == chess.WHITE:
            cursor += 1
            continue
        try:
            move = target.parse_san(move_text[0].rstrip("!?"))
        except ValueError:
            cursor += 1
            continue
        # A repeated reply can start a continuation of an earlier sibling
        # variation. Prefer the sibling where the next explicit move is legal.
        if number and parent is not current and parent.has_variation(move) and parent.parent:
            following_number = _NUMBER.match(text, move_text.end())
            following = _SAN.match(text, following_number.end()) if following_number else None
            if following:
                for sibling in parent.parent.variations:
                    candidate = sibling.board()
                    try:
                        reply = candidate.parse_san(move_text[0].rstrip("!?"))
                        candidate.push(reply)
                        candidate.parse_san(following[0].rstrip("!?"))
                    except ValueError:
                        continue
                    candidate.pop()
                    parent, target, move = sibling, candidate, reply
                    break
        annotate(cursor)
        move_count += 1
        if move_count > 20_000:
            raise ValueError("PGN has too many moves")
        nag = _NAGS.get(move_text[0][len(move_text[0].rstrip("!?")):])
        node = parent.variation(move) if parent.has_variation(move) else parent.add_variation(move)
        if nag:
            node.nags.add(nag)
        if bold:
            parent.promote_to_main(node)
            main = node
        current = node
        board = target
        board.push(move)
        start = cursor = move_text.end()
    else:
        annotate(cursor)
    if main is game or board.ply() != main.ply() or game.headers["Result"] == "*" or trailing:
        return None
    return game.accept(chess.pgn.StringExporter(columns=None))
