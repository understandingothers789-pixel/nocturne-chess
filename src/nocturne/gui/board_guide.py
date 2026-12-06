"""Help shown by the question mark beside the chessboard."""

from html import escape


def board_guide_html(actions, active_layout):
    # Share layout descriptions with the Display menu so the two stay in sync.
    layouts = "".join(
        f"<p><b>{escape(action.text())}</b>"
        f"{' · selected' if key == active_layout else ''}<br>{escape(action.toolTip())}</p>"
        for key, action in actions.items()
    )
    return (
        "<h3>Move, navigate and mark the board</h3>"
        "<p>Drag a piece or click it, then click a destination. A gold outline marks your selection. "
        "Dark dots mark legal destinations and dark rings mark captures. The highlighted pair of squares "
        "marks the last move. A red king square means check.</p>"
        "<p><b>Flip</b> swaps the sides on screen. <b>Copy FEN</b> copies the current position. "
        "Click a move in <b>Game Moves</b> to return to it, or use the navigation buttons at the bottom. "
        "The left and right arrows beside the study tabs scroll the tab strip.</p>"
        "<p>Right-click a square to mark it blue. Right-drag between squares to draw a gold arrow. "
        "Repeat the gesture to remove that mark. <b>Display → Clear arrows and marks</b> also ends "
        "move previews and interrupts active automation.</p>"
        "<p>When <b>Smart Move</b> is enabled, click a recommendation’s destination to play it. "
        "Select the piece first if several moves end on the same square and you want a specific one.</p>"
        "<h3>Read an analysis row</h3>"
        "<p><b>Stockfish</b> evaluates moves from White’s perspective. +1.00 is an advantage for White "
        "of about one pawn, and −1.00 favors Black. On evaluation badges, M4 means White can mate in four "
        "and −M4 means Black can. <b>MultiPV</b> controls how many candidates the engine searches at once.</p>"
        "<p><b>Maia</b> predicts how often an equally rated player would choose each move. It uses the "
        "selected Lichess blitz rating and up to eight board positions along the game line. "
        "A 25% move badge means the model expects that move in one out of four such decisions. "
        "<b>Moves by Rating</b> shows how those predictions change across the calculated ratings.</p>"
        "<p><b>Leela WDL</b> estimates win, draw and loss for the selected side and rating matchup. "
        "Maia’s separate outcome bar shows White’s expected score, counting a draw as half a win. "
        "<b>Blunder Meter</b> groups Maia’s move probabilities by Stockfish evaluation loss. "
        "Inspect an individual move to see whether its assessment is inferred or supported by a score.</p>"
        "<h3>Explore lines and earlier analysis</h3>"
        "<p>Hover over an analysis move to preview it. Use the mouse wheel to step through the preview "
        "when wheel previews are enabled. Left-click a move to play up to it. When the preview shows "
        "the second move or later, right-click the line to open that position. "
        "At the first move or with no preview, right-click opens the line menu.</p>"
        "<p><b>Analysis history</b> opens the available 1M, 2M, 4M and later node checkpoints. "
        "Select <b>Live</b> to return to the current search. <b>Rank at that time</b> shows the saved order. "
        "<b>Keep moves in place</b> lines up matching moves to compare checkpoints. "
        "Maia percentages use the rating currently selected.</p>"
        "<p><b>More details</b> includes background capture and the range scanned by <b>Find tactics</b>. "
        "Stop analysis to scan the displayed lines for checkmates and clear ways to win material. "
        "Material study rows explain positions with unusual sets of pieces. "
        "A new search replaces individual checkpoints as it reaches them.</p>"
        "<p><b>Display → Appearance → Move time graph</b> shows how long each player spent on individual moves when "
        "the game includes timing data. Hover to preview the position or click to jump to the move. "
        "Find keyboard bindings under <b>Display → Commands → Keyboard shortcuts</b>.</p>"
        "<h3>Board arrow layouts</h3>"
        "<p>Choose a layout under <b>Display → Board arrow layout</b>. Rank badges count from 1. "
        "Evaluation badges show Stockfish’s score. Scores outside ±9.99 pawns use 9.99+ or −9.99−, "
        "and a question mark means the score is unavailable. The expected-score layout uses a 0–100 scale.</p>"
        + layouts
    )
