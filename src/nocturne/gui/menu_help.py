"""Plain-language help for menu commands, including generated choices."""

import re

HELP = {
    'Study': 'Create or rename study tabs.',
    'Position setup': 'Set up a custom board or a Chess960 starting position.',
    'Import': 'Open a PGN file or import FEN and PGN text.',
    'Save / Export': 'Save to your library, export PGN, save Special Positions or export a board image.',
    'Copy': 'Copy the game as PGN or the current position as FEN.',
    'Library': 'Browse saved games, Special Positions and bookmarks, or open the PGN folder.',
    'Browse Special Positions': 'Open a game or position saved in the Special Positions folder.',
    'Browse saved bookmarks': 'Find a marked position in your saved studies and jump to it.',
    'PGN tools': 'Edit notation or display the raw PGN tab.',
    'Navigate': 'Move to the beginning, end, previous move or next move.',
    'Variations': 'Navigate, promote or delete game variations.',
    'Bookmarks': 'Add a bookmark or jump to a saved position.',
    'Analysis controls': 'Start or stop analysis of the current position.',
    'Game analysis': 'Configure, pause or cancel game review and deeper mistake checks.',
    'Play candidate': 'Play one of the first three engine suggestions. Shortcuts: Alt+1 to Alt+3.',
    'Automation': 'Run self-play, auto-evaluate a line or analyze positions automatically on navigation.',
    'Snapshot tools': 'Capture engine results to disk and compare saved snapshots. These are separate from in-memory Analysis History.',
    'Layout': 'Arrange panels, reset their positions or choose a layout preset.',
    'Appearance': 'Change board styling, coordinates, clocks, animation and light appearance.',
    'Board overlays': 'Configure analysis arrows and saved continuation arrows.',
    'Analysis display': 'Change variation text, visible rows, statistics and move previews.',
    'Maia display': 'Show or hide Maia insights and evaluation-bar details.',
    'Mouse interaction': 'Configure Smart Move and mouse-wheel navigation or previews.',
    'Commands': 'Search commands or customize keyboard shortcuts.',
    'Engines / Profiles': 'Choose a UCI engine, switch profiles or edit engine options.',
    'Resources': 'Set Stockfish threads, CPU budget and hash memory.',
    'Search limits': 'Configure normal analysis, auto-evaluation and self-play limits.',
    'Models': 'Configure Maia predictions and whether Maia and Leela may run together.',
    'Source': 'Choose Lichess Masters, Lichess players or ChessDB.',
    'Player filters': 'Filter the Lichess player database by game speed and rating.',
    'Lichess access': 'Enter, create or clear your Lichess access token.',
    'Database settings': 'Enable or disable background database statistics.',
    'Coverage scan': 'Find where the current line leaves the opening database, or cancel the scan.',

    'New game': 'Choose players, colors and time controls for a new game.',
    'New study tab': 'Open a separate study without closing your current game.',
    'Rename study': 'Change the name shown on the current study tab.',
    'Set up position': 'Place pieces and choose the side to move for a custom position.',
    'New Chess960 position': 'Choose a Chess960 starting arrangement.',
    'Open PGN': 'Choose a PGN file containing games to open.',
    'Load FEN / PGN from clipboard': 'Import the position or game currently copied to your clipboard.',
    'Edit / paste PGN': 'Open the PGN editor to paste or edit game notation.',
    'Enter FEN / PGN': 'Enter a position (FEN) or a complete game (PGN).',
    'Save to library': 'Save the current game and study in the local game library.',
    'Save this game as PGN': 'Choose a file name and location for a PGN copy of this game.',
    'Save to Special Positions': 'Save a named PGN copy in your Special Positions folder.',
    'Saved PGNs / game library': 'Browse and open games saved on this device.',
    'Open saved PGN folder': 'Open the folder containing automatically saved PGN files.',
    'Write PGN to clipboard': 'Copy the game, variations and comments as PGN text.',
    'Write FEN to clipboard': 'Copy only the current board position as FEN text.',
    'Show database explorer': 'Display opening moves and results from the selected database.',
    'Enable database statistics': 'Fetch opening statistics for the current position.',
    'Lichess Masters database (Recommended)': 'Use games from master-level over-the-board play as the opening reference.',
    'Lichess players (Amateurs)': 'Use Lichess player games, filtered by the selected rating and time control.',
    'ChessDB · cloud analysis': 'Use ChessDB cloud engine analysis for the current position.',
    'Set up optional GPU runtime': 'Download and configure optional GPU support for Maia inference.',
    'Smart Move · click recommended destinations': 'Play a recommended move by clicking its destination without first selecting a piece.',
    'Show saved continuation arrows': 'Mark continuations already recorded in the current game tree.',
    'Show Maia insights': 'Display human move predictions, rating curves and move assessments.',
    'Show Game Line notes': 'Display comments and annotations in the game line.',
    'Show Maia evaluation bar label': 'Show the numeric label on the Maia outcome rail.',
    'Show Maia evaluation bar': 'Display the rail representing White’s expected game score.',
    'Always show five Stockfish rows': 'Reserve at least five candidate rows, even before their analysis arrives.',
    'Detailed analysis statistics': 'Display extra search statistics alongside engine analysis.',
    'Show selective depth (seldepth)': 'Show the deepest branch searched, alongside the normal search depth.',
    'Wheel navigates game moves': 'Step through the game with the mouse wheel over the board or Game Moves.',
    'Wheel previews analysis moves': 'Use the mouse wheel over a variation to step through its continuation.',
    'Save analysis snapshots at node milestones': 'Keep engine results at configured node milestones for later comparison.',
    'Compare saved analysis snapshots': 'Compare engine results previously captured at different search sizes.',
    'Show raw PGN data': 'Display the text representation of the current game in a separate tab.',
    'Quit': 'Close Hogwarts Chess Analysis.',
    'Root': 'Go to the starting position of this game.',
    'End': 'Go to the last move of the current line.',
    'Backward': 'Go back one move.',
    'Forward': 'Go forward one move along the current line.',
    'Return to main line': 'Return from a variation to the main line at this move number.',
    'Previous variation': 'Switch to the previous sibling variation.',
    'Next variation': 'Switch to the next sibling variation.',
    'Promote variation to main line': 'Make the current variation the main continuation.',
    'Delete current line': 'Remove the current variation from the game tree.',
    'Edit comment / annotations': 'Add a comment or a chess annotation symbol to this position.',
    'Bookmark this position': 'Give this position a name so you can return to it quickly.',
    'Go': 'Start engine analysis of the current position.',
    'Halt': 'Stop the current engine search.',
    'Analyze all legal moves again': 'Remove the targeted-move restriction and search all legal moves.',
    'Analyze entire line': 'Choose a search time and analyze positions along the current line.',
    'Pause / resume game analysis': 'Pause an ongoing line review, or continue where it stopped.',
    'Cancel game analysis': 'Stop reviewing the line; completed results remain available.',
    'Game Review': 'Inspect the game review and its move assessments.',
    'Confirm mistakes with deeper analysis': 'Search suspected mistakes more deeply during game review.',
    'Engine diagnostics': 'Inspect the engine connection and UCI communication.',
    'Flip board': 'Switch between White and Black at the bottom of the board.',
    'Arrange panels': 'Unlock panels so you can drag, dock and resize them.',
    'Reset layout': 'Restore the default panel arrangement.',
    'Classic Nibbler layout': 'Apply the classic board and analysis arrangement.',
    'Analysis on the left': 'Place analysis panels to the left of the board.',
    'Board appearance': 'Choose board colors, piece style and other appearance settings.',
    'Save board image': 'Export an image of the current board.',
    'Command palette': 'Find and run a command by typing its name.',
    'Keyboard shortcuts': 'View and customize command shortcuts.',
    'Choose engine': 'Select the UCI engine used for Stockfish-style analysis.',
    'Choose Syzygy folder': 'Select local Syzygy tablebase files for endgame probing.',
    'Engine profiles and options': 'Manage engine executables and their UCI settings.',
    'Auto-play engines from this position': 'Let the engine play both sides from here. Run the command again to pause or resume. Use [ and ] to lower or raise the nodes per move.',
    'Auto-evaluate entire line': 'Evaluate successive positions from here to the end of the selected line and open Analysis History. Choose its node limit under Engine → Search limits.',
    'Restart selected engine': 'Stop and reconnect the currently selected UCI engine.',
    'Enable local Maia predictions': 'Predict human move choices at the selected rating using the bundled Maia model.',
    'Expand all analysis lines': 'Show the full continuation for every candidate row.',
    'Show Maia rods (moves above 10%)': 'Mark moves Maia predicts more than 10% of players will choose at the selected rating.',
    'Use only one of Maia or Leela': 'Enable one of these models at a time to reduce simultaneous analysis work.',
    'Maia panels on the right': 'Place the Maia insights beside the analysis panel.',
    'Create a Lichess access token': 'Open Lichess in your browser to create an access token.',
    'Clear saved access token': 'Remove the stored Lichess token from this device.',
    'Refresh database results': 'Request fresh opening database results for this position.',
    'Find where this line leaves the database': 'Check the current line for the first move missing from the selected database.',
    'Cancel database coverage scan': 'Stop checking database coverage along the line.',
    'Pause / continue': 'Pause the game and clocks, or continue playing.',
    'Offer / claim draw': 'Offer a draw or claim one when the rules allow it.',
    'Resign': 'End the game by resigning for the current player.',
}


HELP.update({
    'MultiPV': 'Choose how many candidate moves the engine searches at once. Each has its own evaluation and continuation. More lines can reduce the depth reached in the same time.',
    'Threads': 'Choose the number of CPU search threads. More threads use more processor capacity; leaving some free can keep other apps responsive.',
    'Hash': 'Set the maximum RAM used for the engine’s position cache. Hogwarts Chess Analysis can start with less when memory is busy and grow it on later searches.',
    'Stockfish CPU budget': 'Limit the selected engine’s CPU use on Windows. Lower percentages leave more processor time for other applications and may slow analysis.',
    'Active engine': 'Select which saved UCI engine profile is used for analysis and engine play.',
    'Analysis limits': 'Choose whether analysis runs continuously, stops at a node count, or uses time and depth limits.',
    'Continuous': 'Search the position until you press Stop or move to another position.',
    'Node limit': 'Stop each search after the configured number of nodes, which count positions searched.',
    'Time / depth limits': 'Use the configured time or search depth to end analysis instead of searching continuously.',
    'Set limits': 'Edit the time, depth and node limits used for analysis.',
    'Normal nodes per position': 'Use Ctrl+[ or Ctrl+] to lower or raise both Analyze and auto-evaluation limits.',
    'Auto-evaluation nodes per position': 'Use Ctrl+[ or Ctrl+] to lower or raise both Analyze and the next auto-evaluation run’s limits.',
    'Auto-play nodes per move': 'Use [ or ] to lower or raise the number of nodes searched before each self-play move.',
    'Stockfish variation text size': 'Change the text size of engine variation lines to make them easier to read.',
    'Position bookmarks': 'Jump to a position you previously bookmarked in this study.',
    'Coordinates': 'Show file letters and rank numbers around the board.',
    'Clocks': 'Show remaining time for both players when available, including clocks saved in imported PGNs.',
    'Analysis overlays': 'Show analysis move markers and evaluation overlays on the board.',
    'Detailed clock format': 'Show hours and tenths of a second, or the original PGN clock text when available.',
    'Move time graph': 'See how long each player spent per move on the current line. Hover a bar to preview its position, or click to jump there.',
    'Evaluation graph': 'Show the evaluation history graph. Click a point to visit its position.',
    'Move animations': 'Animate pieces as moves are played or navigated.',
    'Light appearance': 'Use the light interface color scheme instead of the dark scheme.',
    'Preview moves on a small board near cursor': 'Show a small board near your pointer when hovering over a variation move.',
    'Maia-3 79M': 'Configure local predictions of human move choices. Maia predicts player behavior at a rating rather than replacing the main analysis engine.',
    'Inference device': 'Choose whether Maia uses an available GPU or the CPU to calculate predictions.',
    'Auto · GPU when available': 'Use an available supported GPU for Maia, with CPU fallback if needed.',
    'CPU only': 'Run Maia predictions on the processor without using GPU inference.',
    'Lichess blitz rating (equal-rated opponent)': 'Select the player rating used for Maia’s human-move predictions, assuming an equally rated opponent.',
    'Lichess game speed': 'Filter the Lichess player database by time control. This does not change the Masters database.',
    'Lichess rating groups': 'Filter Lichess player games by rating group. Masters results are unfiltered.',
    'Automatically analyze when selecting a position': 'Start fresh analysis when you navigate to a position. Turn this off to start searches manually.',
    'Lichess access token': 'Enter a Lichess token to access authenticated opening databases. The stored token can be cleared from the Database menu.',
    'Available on Windows': 'This control requires Windows and is unavailable on this platform.',
})


def menu_help(action, menu):
    label = action.text().replace('&', '').replace('…', '').split('\t')[0].strip()
    if not label and hasattr(action, 'defaultWidget') and action.defaultWidget():
        label = action.defaultWidget().accessibleName() or menu.title().replace('&', '')
    explicit = action.toolTip()
    if explicit and explicit != action.text():
        return explicit
    if label in HELP:
        return HELP[label]
    base = label.split(' · ', 1)[0]
    if match := re.match(r'(MultiPV|Threads|Hash|Stockfish CPU budget) \(', base):
        base = match[1]
    if base in HELP:
        return HELP[base]
    title = menu.title().replace('&', '')
    context = title.split(' · ', 1)[0]
    if match := re.match(r'(MultiPV|Threads|Hash|Stockfish CPU budget) \(', context):
        context = match[1]
    if label.startswith('Current device'):
        return 'Shows the processor or GPU reported by the current Maia worker.'
    if 'Choose' in label and 'engine' in label.lower():
        return 'Choose and detect a UCI engine first so Hogwarts Chess Analysis can discover its supported search settings.'
    if context.startswith('MultiPV'):
        return ('Enter a custom number of candidate lines to search.' if label == 'Custom' else
                f'Search {label} candidate lines at once. More lines spread the search effort across more moves.')
    if context in ('Threads', 'Hash'):
        if label == 'Custom':
            return ('Enter the maximum hash size in MB.' if context == 'Hash'
                    else 'Enter a custom number of engine search threads.')
        if label.startswith('Engine default'):
            return f'Remove the saved override and use the engine’s default {context.lower()}.'
        if context == 'Hash':
            return f'Allow up to {label} for the engine’s position cache, subject to available RAM.'
        return f'Use {label} CPU search threads.'
    if 'blitz rating' in title:
        return f'Predict human move choices for a {label} Elo player against an equally rated opponent.'
    if context == 'Active engine':
        return f'Use the saved engine profile {label} for analysis and engine play.'
    if context == 'Position bookmarks':
        return f'Go to the bookmarked position {label} in this study.'
    if action.menu():
        return f'Open {label} settings and choices.'
    if 'node' in title.lower():
        if base == 'Reset to default':
            return f'Restore the default node limit for {context.lower()}.'
        if label == 'Custom':
            return f'Enter a custom node count for {context.lower()}. Nodes count positions searched; larger values usually take longer.'
        if label.startswith('Unlimited'):
            return 'Search without a node limit until stopped manually or by another enabled limit.'
        return f'Set the search limit for {title.split(" · ")[0]} to {label}. Nodes count positions searched by the engine.'
    if 'rating groups' in title:
        return f'Filter Lichess games to the {label} rating group.'
    if 'game speed' in title:
        return f'Filter Lichess games by time control: {label}.'
    if label.startswith('Execute candidate '):
        return f'Play the first move of engine candidate {label.rsplit(" ", 1)[-1]}.'
    return ""
