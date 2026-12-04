"""Find short, concrete tactics in a legal engine continuation."""

from dataclasses import dataclass

import chess


PIECE_VALUES = (0, 1, 3, 3, 5, 9, 0)


@dataclass(frozen=True)
class Tactic:
    ply: int
    title: str
    explanation: str
    example: str = ""


def _material(board, side):
    return sum(value * (board.pieces_mask(piece, side).bit_count()
                        - (board.pieces_mask(piece, not side)).bit_count())
               for piece, value in enumerate(PIECE_VALUES) if value)


def _piece_location(board, square):
    return f"{chess.piece_name(board.piece_type_at(square))} on {chess.square_name(square)}"


def _mate_in_one(board):
    for move in list(board.legal_moves):
        board.push(move)
        mate = board.is_checkmate()
        board.pop()
        if mate:
            return True
    return False


def _winning_example(board, threats, baseline, recorded_reply):
    """Each immediate defense must leave a legal capture with a clear payoff."""
    side = not board.turn
    example = None
    for reply in list(board.legal_moves):
        show_example = example is None or reply.uci() == recorded_reply
        reply_san = board.san(reply) if show_example else None
        board.push(reply)
        winning_capture = None
        for attacker, target in threats:
            capture = chess.Move(attacker, target)
            if (reply.to_square == target or board.color_at(target) != (not side)
                    or not board.is_legal(capture)):
                continue
            board.push(capture)
            gain = _material(board, side) - baseline
            if gain >= 2:
                for counter_capture in list(board.generate_legal_captures()):
                    board.push(counter_capture)
                    gain = min(gain, _material(board, side) - baseline)
                    board.pop()
                    if gain < 2:
                        break
            wins = gain >= 2 and not _mate_in_one(board)
            board.pop()
            if wins:
                winning_capture = capture
                break
        if winning_capture and show_example:
            example = (reply_san, board.san(winning_capture))
        board.pop()
        if not winning_capture:
            return None
    return example


def tactic_patterns(fen, pv, plies=12, min_ply=4):
    """Report at most one concrete tactic per move, with a plain-language explanation."""
    board = chess.Board(fen)
    found = []
    for ply, uci in enumerate(pv[:plies], 1):
        move = board.parse_uci(uci)
        if ply < min_ply:
            board.push(move)
            continue
        side = board.turn
        balance = _material(board, side)
        san = board.san(move)
        player = "White" if side else "Black"
        old_attacks = board.attacks(move.from_square)
        board.push(move)
        if board.is_checkmate():
            found.append(Tactic(ply, "Checkmate", f"{player} plays {san}. The king is in check and has no legal escape."))
            break
        direct = [(move.to_square, target) for target in board.attacks(move.to_square) - old_attacks
                  if board.color_at(target) == (not side) and board.piece_type_at(target) not in (chess.KING, chess.PAWN)]
        checking = board.checkers()
        revealed = [(source, target) for source in board.pieces(chess.BISHOP, side)
                    | board.pieces(chess.ROOK, side) | board.pieces(chess.QUEEN, side)
                    if source != move.to_square
                    for target in board.attacks(source)
                    if board.color_at(target) == (not side) and board.piece_type_at(target) not in (chess.KING, chess.PAWN)
                    and chess.between(source, target) & chess.BB_SQUARES[move.from_square]]

        baseline = max(balance, _material(board, side))
        motifs = []
        if len(direct) >= 2 or (direct and move.to_square in checking):
            targets = [_piece_location(board, square) for _, square in direct]
            if move.to_square in checking:
                targets.insert(0, "the king")
            explanation = f"The {_piece_location(board, move.to_square)} attacks " + " and ".join(targets) + "."
            motifs.append(("Fork", direct, explanation))
        if len(revealed) == 1 and move.to_square in checking:
            source, target = revealed[0]
            motifs.append(("Discovered attack", revealed,
                           f"The check also uncovers an attack by the {_piece_location(board, source)} "
                           f"on the {_piece_location(board, target)}."))
        if len(direct) == 1 and any(source != move.to_square for source in checking):
            source = next(source for source in checking if source != move.to_square)
            motifs.append(("Discovered check", direct,
                           f"The {_piece_location(board, source)} now gives check. "
                           f"The moved piece attacks the {_piece_location(board, direct[0][1])}."))
        pins = [(source, target) for source, target in direct + revealed
                if board.piece_type_at(source) in (chess.BISHOP, chess.ROOK, chess.QUEEN)
                and board.is_pinned(not side, target)
                and source in board.pin(not side, target)]
        if len(pins) == 1:
            source, target = pins[0]
            motifs.append(("Pin", pins,
                           f"The {_piece_location(board, source)} pins the {_piece_location(board, target)} "
                           "to its king. Moving it off that line would expose the king to check."))

        recorded_reply = pv[ply] if ply < len(pv) else None
        for title, threats, explanation in motifs:
            if example := _winning_example(board, threats, baseline, recorded_reply):
                reply, capture = example
                found.append(Tactic(ply, title, f"{player} plays {san}. {explanation}",
                                    f"Every reply leaves a winning capture. For example, after {reply}, {player} plays {capture}."))
                break
    return found
