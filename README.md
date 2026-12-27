# Hogwarts Chess Analysis

Formerly Chess Potter Analysis and Nocturne Chess.

A native, offline Windows chess analysis GUI inspired by Nibbler. You supply
Stockfish or another UCI executable. **Maia-3 79M is bundled for local human-move predictions.**
See [Maia controls, insights and reproducibility](docs/MAIA.md).

**Display → Arrange panels** unlocks a customizable workspace. Drag the Board,
Analysis / PGN, Game moves, Database explorer or Evaluation graph header to move
it, dock it beside another panel, stack panels as tabs, or detach it into a
separate window. Drag dividers to resize docked panels; use a detached window's
edges or corners to resize horizontally, vertically or diagonally. The board
stays square. **Done** locks your arrangement; it is saved locally and restored
locked after reopening. **Display → Reset layout** restores the classic view.
The **Classic Nibbler layout** and **Analysis on the left** presets also remain
available. Database and graph visibility still follow their existing settings.

The 0.5 direction replaces the earlier custom-engine product. Historical engine
source/tests remain for reproducibility; they are excluded from the desktop bundle.

![Nocturne Chess 0.5.7.131 analyzing a game with Stockfish, Maia, and the Moves by Rating and Blunder Meter panels](docs/nocturne-131-latest.png)

*Native application capture of Nocturne Chess 0.5.7.131.*

**[Download Hogwarts Chess Analysis 0.5.7.250 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.250/HogwartsChessAnalysis-0.5.7.250-Windows-x64-unsigned.zip?download=1).** Copy a numbered game from an article and press **Ctrl+Shift+V**. The importer can preserve prose between moves as PGN comments. If several Black replies are plausible, mark the actual reply with its number (for example, `3...Nc6`). This version also improves database scans, Stockfish variation caching, engine selection and depth-based self-play. Windows release tests and the packaged startup check passed. A separate full Windows run failed one Chess960 move-menu test that passed on Linux.

**[Download Hogwarts Chess Analysis 0.5.7.249 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.249/HogwartsChessAnalysis-0.5.7.249-Windows-x64-unsigned.zip?download=1).** Use Engine → Engines / Profiles → Choose engine… → Delete downloaded Stockfish builds… to free disk space. The chooser lists the size of each download and asks for confirmation before deleting it. Windows tests and the packaged startup check passed.

**[Download Hogwarts Chess Analysis 0.5.7.248 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.248/HogwartsChessAnalysis-0.5.7.248-Windows-x64-unsigned.zip?download=1).** Adds a self-play dialog with adjustable search depth and MultiPV. Windows tests and the packaged startup check passed.

**[Download Hogwarts Chess Analysis 0.5.7.247 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.247/HogwartsChessAnalysis-0.5.7.247-Windows-x64-unsigned.zip?download=1).** Adds depth-50 self-play with three principal variations and saves the completed evaluation on each played move. Windows regression tests and packaged startup checks passed.

**[Download Hogwarts Chess Analysis 0.5.7.246 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.246/HogwartsChessAnalysis-0.5.7.246-Windows-x64-unsigned.zip?download=1).** Based on version 245. Stockfish continues to analyze as you click Next after switching studies. Live analysis can run during navigation while an auto-evaluation remains paused. The renamed app has a new gold knight icon. Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.245 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.245/ChessPotterAnalysis-0.5.7.245-Windows-x64-unsigned.zip?download=1).** Based on version 244. Reopening a study keeps its latest analysis. Long PGN comments survive library saves, adjacent pasted games keep their own moves and results, and malformed evaluation values show an import error. Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.244 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.244/ChessPotterAnalysis-0.5.7.244-Windows-x64-unsigned.zip?download=1).** Rebuilt from version 241. Includes study tab restoration, resumable auto-evaluation, faster saved-game previews, and fewer database writes during autosave. Focused Windows tests and the packaged startup check passed.

**[Download Chess Potter Analysis 0.5.7.243 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.243/ChessPotterAnalysis-0.5.7.243-Windows-x64-unsigned.zip?download=1).** Rebuilt from the version 240 application source. Focused Windows tests and the packaged startup check passed.

**[Download Chess Potter Analysis 0.5.7.242 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.242/ChessPotterAnalysis-0.5.7.242-Windows-x64-unsigned.zip?download=1).** Rebuilt from the version 240 application source. Focused Windows tests and the packaged startup check passed.

**[Download Chess Potter Analysis 0.5.7.241 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.241/ChessPotterAnalysis-0.5.7.241-Windows-x64-unsigned.zip?download=1).** Based on version 240. Restores open studies and the active tab, preserves paused auto-evaluation across studies, and speeds up saved-game previews. Identical autosaves avoid rewriting library rows. Focused Windows tests and the packaged startup check passed.

**[Download Chess Potter Analysis 0.5.7.240 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.240/ChessPotterAnalysis-0.5.7.240-Windows-x64-unsigned.zip?download=1).** Rebuilt from the version 238 application source. Focused Windows tests and the packaged startup check passed.

**[Download Chess Potter Analysis 0.5.7.239 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.239/ChessPotterAnalysis-0.5.7.239-Windows-x64-unsigned.zip?download=1).** Speeds up PGN imports and opening coverage preparation, fixes stale PGN search details and disappearing move-risk highlights, and adds saved node counts and MultiPV settings to PGN exports. Find the move time graph under **Display → Appearance**. Focused Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.238 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.238/ChessPotterAnalysis-0.5.7.238-Windows-x64-unsigned.zip?download=1).** Right-click opens the position shown in a Stockfish or Leela preview beyond the first move, whether reached by hovering or scrolling. Focused Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.237 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.237/ChessPotterAnalysis-0.5.7.237-Windows-x64-unsigned.zip?download=1).** Keeps tooltips clear of variation rows and the preview board. Right-click opens a deeper preview with either engine paused, and Find Tactics now favors clear wins with an example reply and capture. Focused Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.236 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.236/ChessPotterAnalysis-0.5.7.236-Windows-x64-unsigned.zip?download=1).** Shortens the Stockfish handoff when stepping forward, keeps cached analysis available, and labels a carried continuation while fresh results are pending. Focused Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.235 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.235/ChessPotterAnalysis-0.5.7.235-Windows-x64-unsigned.zip?download=1).** Updates the board guide and revises tooltips for arrow layouts, analysis history, move previews, engine settings and other controls. Focused Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.234 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.234/ChessPotterAnalysis-0.5.7.234-Windows-x64-unsigned.zip?download=1).** Adds visible left and right arrows and tooltips to the tab scrolling buttons. Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.233 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.233/ChessPotterAnalysis-0.5.7.233-Windows-x64-unsigned.zip?download=1).** Fixes Lichess analysis links for longer games and copies the full PGN when a shorter link is needed. Windows explorer tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.232 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.232/ChessPotterAnalysis-0.5.7.232-Windows-x64-unsigned.zip?download=1).** Prevents blank PGNs from creating studies while preserving FEN position imports. Focused Windows tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.231 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.231/ChessPotterAnalysis-0.5.7.231-Windows-x64-unsigned.zip?download=1).** Shows Maia move percentages at saved analysis checkpoints and updates the app icon. Windows analysis history tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.230 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.230/ChessPotterAnalysis-0.5.7.230-Windows-x64-unsigned.zip?download=1).** Uses available memory up to the configured engine hash limit. Focused resource tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.229 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.229/ChessPotterAnalysis-0.5.7.229-Windows-x64-unsigned.zip?download=1).** Imports compact annotated website scores with game details, comments, and variations. Windows PGN tests and packaged startup checks passed.

**[Download Chess Potter Analysis 0.5.7.228 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.228/ChessPotterAnalysis-0.5.7.228-Windows-x64-unsigned.zip?download=1).** Updates the Chess Potter icon. Windows packaging tests and startup checks passed.

**[Download Chess Potter Analysis 0.5.7.227 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.227/ChessPotterAnalysis-0.5.7.227-Windows-x64-unsigned.zip?download=1).** Renames the application and adds the Chess Potter channel icon. Focused Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.226 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.226/NocturneChess-0.5.7.226-Windows-x64-unsigned.zip?download=1).** Refines the analysis clock strip with compact player panels, color markers and quieter last-move times. Focused Windows clock tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.225 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.225/NocturneChess-0.5.7.225-Windows-x64-unsigned.zip?download=1).** Reapplies MultiPV for each search, configures engine options after new-study resets, and prevents hover from hiding the first result in an empty candidate row. Focused Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.224 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.224/NocturneChess-0.5.7.224-Windows-x64-unsigned.zip?download=1).** The move time graph previews positions on hover and opens them on click, with a refreshed chart layout. The Nibbler evaluation layouts have clearer names. Focused Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.223 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.223/NocturneChess-0.5.7.223-Windows-x64-unsigned.zip?download=1).** Clocks show minutes and seconds, with hours when needed. Nibbler circles match Lichess evaluation sizing, and earlier centipawn and expected-score formats are available in the arrow layout menu. Focused Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.222 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.222/NocturneChess-0.5.7.222-Windows-x64-unsigned.zip?download=1).** Clocks default to a compact format and show each player's last-move time when available. The detailed format is under Display → Appearance, and the optional move time graph is under Display. Focused Windows clock tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.221 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.221/NocturneChess-0.5.7.221-Windows-x64-unsigned.zip?download=1).** Stockfish arrow circles show signed decimal pawn evaluations. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.220 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.220/NocturneChess-0.5.7.220-Windows-x64-unsigned.zip?download=1).** Maia's active CPU or GPU remains visible under Details and Engine → Models → Maia-3 79M → Inference device. Moves by Rating no longer previews the board on hover. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.219 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.219/NocturneChess-0.5.7.219-Windows-x64-unsigned.zip?download=1).** Hover a Maia graph move to preview it. Right-click Maia or database moves to copy SAN or UCI notation. Navigation buttons show their keyboard shortcuts. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.218 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.218/NocturneChess-0.5.7.218-Windows-x64-unsigned.zip?download=1).** Click a move below Moves by Rating to play it and add it to the game. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.217 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.217/NocturneChess-0.5.7.217-Windows-x64-unsigned.zip?download=1).** Leela clears its engine search tree when the WDL perspective or rating matchup changes, so a board flip starts the new perspective with fresh search state. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.216 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.216/NocturneChess-0.5.7.216-Windows-x64-unsigned.zip?download=1).** The Lichess arrow uses a compact PGN when annotations would otherwise stop the game from loading. It keeps the move tree and jumps to the selected position. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.215 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.215/NocturneChess-0.5.7.215-Windows-x64-unsigned.zip?download=1).** Adds Stockfish variation menu tooltips and fixes pinning, PGN copying and checkpoint menu actions. Leela follows board flips when Follow board is enabled. Lichess Masters preloads the next five positions and shows a loading state while results are pending. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.214 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.214/NocturneChess-0.5.7.214-Windows-x64-unsigned.zip?download=1).** Scrolled Stockfish previews reuse positions, and Leela opens the displayed continuation even when newer analysis is queued. Right-click a scrolled preview line to open the position shown. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.213 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.213/NocturneChess-0.5.7.213-Windows-x64-unsigned.zip?download=1).** UCI engine profiles offers separate buttons for the latest official and development Stockfish builds. Arrow badges are slightly larger and keep a steadier text size. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.212 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.212/NocturneChess-0.5.7.212-Windows-x64-unsigned.zip?download=1).** Fresh rebuild of 211, including full-game Lichess analysis at the selected move. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.211 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.211/NocturneChess-0.5.7.211-Windows-x64-unsigned.zip?download=1).** The explorer’s Lichess button opens the full game at the selected move. If the PGN cannot fit in a Lichess analysis link, Nocturne copies the full PGN for pasting. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.210 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.210/NocturneChess-0.5.7.210-Windows-x64-unsigned.zip?download=1).** The explorer filter fields open calendars, and the Database selector gives direct access to Lichess player rating bands. A new explorer header button opens the current game or position on Lichess. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.209 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.209/NocturneChess-0.5.7.209-Windows-x64-unsigned.zip?download=1).** The build generates and checks the final `NocturneChess.exe` directly and reports its Authenticode status. Includes compact PGN import and Stockfish evaluation labels. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.208 rebuild for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.208/NocturneChess-0.5.7.208-Windows-x64-unsigned-rebuild.zip?download=1).** Fresh build of the same 208 source, including compact PGN import and the Stockfish evaluation arrow layouts. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.208 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.208/NocturneChess-0.5.7.208-Windows-x64-unsigned.zip?download=1).** PGN import recovers compact numbered Chessgames.com scores with missing spaces between SAN moves. Copy or save the imported game to export standard PGN. Includes the board arrow updates from 207. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.207 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.207/NocturneChess-0.5.7.207-Windows-x64-unsigned.zip?download=1).** Nocturne Classic and paired layouts show Stockfish evaluation badges alongside Maia and Leela ranks. The new Lichess · evaluation preset adds scores to the standard Lichess arrows. Nibbler shows centipawns and mate scores in its circles. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.206 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.206/NocturneChess-0.5.7.206-Windows-x64-unsigned.zip?download=1).** The opening explorer reserves space for five complete moves. The Games dialog filters by played move and sample list, and opens selected games on Lichess at the position being explored. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.205 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.205/NocturneChess-0.5.7.205-Windows-x64-unsigned.zip?download=1).** Lichess Explorer adds month ranges, rating bands, and sample games that open in a new study tab. Lichess ranked circles and Nibbler MultiPV share Nibbler's palette. Board arrow presets explain their cutoffs, and the evaluation bar uses a Lichess-style gauge. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.204 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.204/NocturneChess-0.5.7.204-Windows-x64-unsigned.zip?download=1).** Nibbler uses the upstream Stockfish arrow colors, expected-score circles, and score-loss cutoff. Nibbler · MultiPV brings back the earlier Nocturne design with thin rods and numbered circles for the selected candidate lines. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.203 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.203/NocturneChess-0.5.7.203-Windows-x64-unsigned.zip?download=1).** Display → Board arrow layout → Lichess · ranked adds small numbers to visible Stockfish arrows in best-to-worst order. Labels separate when arrows share a destination. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.202 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.202/NocturneChess-0.5.7.202-Windows-x64-unsigned.zip?download=1).** Reuses the Lichess arrow layer and reduces repeated work in board painting, analysis updates, and database move lookup. Equivalent executable paths reuse the running UCI process, and changing launch arguments starts the correct engine profile. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.201 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.201/NocturneChess-0.5.7.201-Windows-x64-unsigned.zip?download=1).** The MultiPV menu and the minus, equals, and plus keys now start or restart the same Stockfish analysis and keep candidate markers in sync. Nibbler rods follow MultiPV rank and count, paired arrows label each source's rank, and Lichess gray brushes match the reference SVG sizing and opacity. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.200 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.200/NocturneChess-0.5.7.200-Windows-x64-unsigned.zip).** Display → Board arrow layout includes Nocturne Classic, Stockfish-only Lichess and Nibbler presets, and three two-source comparisons. The comparison layouts show up to two suggestions per source and draw one two-color arrow for a shared move. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.199 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.199/NocturneChess-0.5.7.199-Windows-x64-unsigned.zip).** Display → Board arrow layout adds Nibbler-inspired, Lichess-inspired, Opening prep, and Focus layouts alongside Nocturne classic. Separate paths and source ranks make overlapping suggestions easier to compare. Opening prep displays loaded database or tablebase moves on the board. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.198 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.198/NocturneChess-0.5.7.198-Windows-x64-unsigned.zip).** Find tactics prioritizes lasting material imbalances and compensated deficits. It shows exchanges such as a minor piece for three pawns and flags deficits of two or more points when the side down material is evaluated above −1.00. Cached position scores take priority over root line scores. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.197 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.197/NocturneChess-0.5.7.197-Windows-x64-unsigned.zip).** Improves compact analysis controls and history, gives Leela a tighter layout under Stockfish, and fits Game Review controls and score cards to narrow windows. PGN actions stay above the editor, the explorer footer stays clear of move rows, and the library shows actions for the selected category. Includes the F11 and MultiPV fixes from 196. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.196 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.196/NocturneChess-0.5.7.196-Windows-x64-unsigned.zip).** F11 self-play immediately starts each next search at the configured node limit. The minus and equals shortcuts apply MultiPV directly from analysis controls, preserve saved checkpoints, and restart the search. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.195 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.195/NocturneChess-0.5.7.195-Windows-x64-unsigned.zip).** The database explorer automatically shows Lichess Endgame Tablebase results for supported standard positions with up to seven pieces when online database lookups are enabled. It displays ranked moves, outcomes, and distance to a capture or pawn move. No Lichess token is needed. Includes the saved Stockfish thread count and analysis history scroll fixes. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.194 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.194/NocturneChess-0.5.7.194-Windows-x64-unsigned.zip).** Fixes search handoffs when the final engine update triggers a stop or restart. Reduces checkpoint capture overhead and prepares Maia’s future positions as the worker needs them. Includes the Leela fix for resuming after temporary pauses. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.193 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.193/NocturneChess-0.5.7.193-Windows-x64-unsigned.zip).** Press minus to lower MultiPV or equals to raise it. Both start analysis immediately when the count changes. Includes Leela startup fixes for enabling it during Stockfish analysis and a longer window for first GPU output. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.192 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.192/NocturneChess-0.5.7.192-Windows-x64-unsigned.zip).** Choosing a thread count turns off the optional one-thread checkpoint override. The Threads menu shows the confirmed engine count when it differs from the saved setting. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.191 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.191/NocturneChess-0.5.7.191-Windows-x64-unsigned.zip).** Stockfish development profiles show the Git commit date and short ID. The downloader reuses installed copies of the same commit, including builds saved by 190, and keeps distinct commits in separate profiles. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.190 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.190/NocturneChess-0.5.7.190-Windows-x64-unsigned.zip).** In UCI engine profiles, choose **Download latest Stockfish development build** to fetch and verify the official Windows prerelease and add it as a separate engine profile. Windows launch errors point to Windows Security notifications. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.189 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.189/NocturneChess-0.5.7.189-Windows-x64-unsigned.zip).** Automatically discovers UCI options for untested profiles and rechecks replaced executables. Profile changes cannot apply pending results to a different profile; detection failures and engines with no configurable options show explicit status. Includes the compact tactic-continuation spacing fix from 188. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.188 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.188/NocturneChess-0.5.7.188-Windows-x64-unsigned.zip).** Removes repeated move numbers and excess line spacing from expanded tactic continuations. Single-space SAN text and continuous move previews eliminate dead hover gaps. Compact tactic rows remain. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.187 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.187/NocturneChess-0.5.7.187-Windows-x64-unsigned.zip).** Restores compact tactic rows showing the motif, ply, move and source lines. Select a row to expand its continuation; other rows stay compact. Retains sacrifice and material-imbalance detection, merges repeated motifs across quiet move orders, and filters harmless discoveries against defended lower-value pieces. Tactic results remain pattern hints, not verified combinations. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.186 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.186/NocturneChess-0.5.7.186-Windows-x64-unsigned.zip).** Find tactics opens a focused results view that temporarily replaces Stockfish and the panels below it. Compact cards show full, wrapped continuations with move previews; Show idea focuses the results, and Back to analysis restores the normal panels. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.185 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.185/NocturneChess-0.5.7.185-Windows-x64-unsigned.zip).** Find tactics now groups shared ideas into review cards with before/after previews, source depth and evaluation, and an Add line action. Improved sacrifice filtering reduces delayed-recapture noise. Analysis history → More details adds optional background checkpoint capture and explanatory tooltips, including the speed tradeoff of finer capture. Tactic results are pattern hints from saved engine lines, not verified combinations. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.184 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.184/NocturneChess-0.5.7.184-Windows-x64-unsigned.zip).** Ctrl + brackets adjust Analyze and auto-evaluation together. Plain brackets adjust self-play. Maia releases its GPU worker before reinstalling the runtime to prevent file locks. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.183 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.183/NocturneChess-0.5.7.183-Windows-x64-unsigned.zip).** Use brackets for finer self-play node steps, Ctrl + brackets for auto-evaluation, and Shift + brackets for Analyze. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.182 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.182/NocturneChess-0.5.7.182-Windows-x64-unsigned.zip).** Fixes the inference-tensor error during Maia’s DirectML setup probe. Windows tests and packaged startup checks passed. DirectML compatibility is checked during GPU setup.

**[Download Nocturne Chess 0.5.7.181 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/releases/download/v0.5.7.181/NocturneChess-0.5.7.181-Windows-x64-unsigned.zip).** Use `[` and `]` to lower and raise the self-play node limit. Hold Shift to adjust auto-evaluation. The node-limit and automation menu tooltips explain the shortcuts. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.180 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/44592435940/artifacts/14565040404).** Maia uses DirectML for new AMD GPU setups and skips legacy ROCm environments. CPU inference remains available. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.179 for Windows (unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/44196895579/artifacts/14380101776).** Includes faster bookmark loading and saved-game previews, immediate Special Positions refresh after saving, and MultiPV directly below Choose Syzygy folder. Open `NocturneChess.exe` in the extracted Nocturne folder. Windows tests and packaged startup checks passed.

**[Download Nocturne Chess 0.5.7.178 for Windows (176 rebuild, unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/44193068397/artifacts/14378801467).** Fresh build of the 176 application source, labeled 178, with the executable named **NocturneChess.exe** inside the Nocturne folder. Windows tests, packaged startup checks including the renamed executable, and live database checks passed. Smart App Control acceptance on your PC remains unverified.

**[Download Nocturne 0.5.7.177 for Windows (176 rebuild, unsigned x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/44190895298/artifacts/14378105735).** Rebuilds the working 0.5.7.176 source with version metadata set to 0.5.7.177. Windows tests, packaged startup checks, and live database checks passed.

**[Download Nocturne 0.5.7.176 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43802131464/artifacts/14196649086).** Returns Threads, CPU budget, Hash, and resource status to the main Engine menu. Windows lint, full desktop tests, packaging, startup checks and live database checks passed.

**[Download Nocturne 0.5.7.175 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43798302432/artifacts/14196140736).** Automatically retries stalled engine startup or silent initial analysis up to three times and reports a diagnostic error if recovery fails. Windows lint, full desktop tests, packaging, startup checks and live database checks passed.

**[Download Nocturne 0.5.7.174 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43775207787/artifacts/14186506418).** Adds Games, Special Positions and Bookmarks views to the saved-game browser with board and move previews, plus direct menu links. Restores native input for ordinary nested menu toggles and Lichess token entry. Windows lint, full desktop tests, packaging, startup checks and live database checks passed.

**[Download Nocturne 0.5.7.173 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43754570326/artifacts/14177188617).** Simplifies menus with task-based submenus, removes duplicate entries and the Dev tab, preserves keyboard shortcuts, adds submenu explanations, and makes command search include nested commands. Display has 11 main rows instead of 31; Engine has 8 instead of 20. Windows lint, full desktop tests, packaging, startup checks and live database checks passed.

**[Download Nocturne 0.5.7.172 — Original Menus, fresh Windows rebuild (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43749260049/artifacts/14176046847).** Fresh rebuild of the last version with the original, ungrouped menus; version 173 reorganized menu items into submenus. Windows lint, full desktop tests, packaging, startup checks and live database checks passed.

**[Download Nocturne 0.5.7.172 — Original Menus for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43748223113/artifacts/14175760801).** Last version with the original, ungrouped menus; version 173 reorganized menu items into submenus. Fixes empty Leela results being marked complete and separates ChessDB/Lichess rate-limit cooldowns. Adds explorer keyboard selection, clearer control tooltips, and a compact explorer header that keeps its buttons accessible. Windows lint, full desktop tests, packaging, startup checks and live database checks passed.

**[Download Nocturne 0.5.7.171 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43699927024/artifacts/14156212574).** Keeps menu explanations visible across the full row and submenu transitions, with immediate updates once help is open. Windows lint, desktop tests, packaging, startup checks and live database checks passed.

**[Download Nocturne 0.5.7.170 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43525697315/artifacts/14086041020).** Recovers Analyze requests made while a failed engine process is shutting down, clears stale jobs after startup errors, and prevents idle stale jobs from turning an Analyze click into Stop. Adds bounded diagnostic entries for each Analyze click. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.169 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43383146037/artifacts/14017472814).** Fixes silent Analyze blockers for recorded game results and paused reviews, and starts one engine search after the analysis view is reset. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.168 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43380708966/artifacts/14017275242).** With Leela enabled, F12 runs Leela contempt analysis alongside Stockfish at each position until Stockfish completes its node-limited search. Leela keeps its GPU workload controls while bypassing its ordinary time/node search limit during F12. Pause, cancellation and Stockfish errors stop the paired Leela search. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.167 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43370808414/artifacts/14012707444).** Keeps engine-preparation status compact while retaining full settings in diagnostics. Analyze clears the paused state and starts an idle engine instead of treating a stale enabled flag as Stop. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.166 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43305495115/artifacts/13983583255).** Fresh rebuild containing the subtle previous-run checkpoint marker from 164 and automatic F12 Analysis History capture from 165. Windows lint, desktop tests, packaging, startup checks and live database check passed. This unsigned rebuild does not guarantee Smart App Control approval.

**[Download Nocturne 0.5.7.165 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43300481523/artifacts/13981683485).** F12 automatically enables Analysis History on start or resume and captures checkpoints from auto-evaluation searches. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.164 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43298530101/artifacts/13979649309).** Uses a subtle dot and tooltip for previous-run analysis checkpoints instead of a gold border. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.163 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43293633536/artifacts/13978423051).** Keeps earlier analysis-history checkpoints when analysis restarts. Previous-run captures have a dotted amber border and dot marker; new captures replace only their matching node-count checkpoint. Higher-count captures remain selectable while the new run is still searching at lower counts. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.162 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43156852351/artifacts/13917105244).** Starts with Stockfish and Leela idle, makes shared Start/Stop follow the Stockfish analysis state, and pauses unfinished Leela work during F12 auto-evaluation. Continues the requested action after an engine is selected. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.161 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43153742549/artifacts/13915935273).** Fresh rebuild verified against the 158 source with the 159 and 160 code changes reapplied. Includes exclusive menu selections, a 1 GB automatic Hash default, elapsed analysis time and immediate database-row sizing. Windows lint, desktop tests, packaging, startup checks and live database check passed. This unsigned rebuild does not guarantee Windows Smart App Control approval.

**[Download Nocturne 0.5.7.160 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43151557495/artifacts/13914152581).** Reserves four complete opening database rows immediately after results arrive and displays engine-reported elapsed search time beside nodes. The default desktop test suite omits the retired built-in search engine tests; use `--include-legacy` to run them too. Windows lint, desktop tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.159 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43149838076/artifacts/13914525193).** Makes MultiPV, node limits and other engine selectors exclusive. Defaults automatic Hash profiles to a 1 GB ceiling without requiring a GPU; custom values remain intact. Initializes Hash without canceling self-play or review. Clarifies that rating curves show the top five moves at the selected Maia rating. Includes the contextual menu explanations from 158. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.158 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43133949305/artifacts/13906318315).** Adds contextual menu explanations beside the menu cascade, including generated choices. Avoids repeated ownership checks and theme restyling during menu hovering. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.157 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43130046201/artifacts/13904228931).** Makes the Game Review evaluation badge smaller. Moves by Rating starts taller, grows with its panel, and uses a compact single-row move legend. Corrects unnecessary chart space reservation in the engine column. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.156 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43124494451/artifacts/13902942589).** Restores compact rating-card headings and purple badges. Blunder Meter starts at its existing height limit, and Masters starts with the remaining space beneath the compact rating chart; both remain adjustable downward. Deferred sizing is canceled when the window closes. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.155 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43121081496/artifacts/13900692682).** Alternates the Masters explorer and full Blunder Meter according to whether the current position has master games. Avoids repeated splitter panel moves and intermediate visibility toggles during layout updates. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.154 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/43118232515/artifacts/13900560156).** Keeps the opening explorer visible with Maia and Leela together, places it below Blunder Meter in their right column, and caps the Moves by Rating chart at 220 pixels. Shared Start/Stop preserves completed Leela results while controlling unfinished searches. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.153 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42938578104/artifacts/13819838257).** Analyze explicitly resumes Leela after Stop, and Stop handles Leela still running after Stockfish finishes. Automatic PGN backups skip studies with fewer than four plies across every saved variation; startup removes their old backups while retaining library records and Special Positions. Skips serialization and disk writes for these short studies. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.152 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42931179851/artifacts/13816736142).** Defaults new installs to Leela at 256 nodes/s and batch size 8. The Analyze/Stop control now stops both Stockfish and Leela. Windows lint, full tests, packaging, startup checks and live database check passed.

**[Download Nocturne 0.5.7.151 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42747468676/artifacts/13732352206).** Adds Normal, Low and Minimal Leela GPU workload presets, optional click-to-analyze mode, and a Stop Leela control. Windows lint, full tests, packaging, packaged startup checks and live database check passed. See the [Leela GPU workload guide](docs/LEELA_GPU_WORKLOAD.md).

**[Download Nocturne 0.5.7.150 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42667686776/artifacts/13697028992).** Preserves Maia and Leela together after restart unless exclusive model selection is enabled. Reduces repeated position hashing, capture copying and candidate-list rebuilding, and stops the history polling timer while hidden. Full Windows validation and packaging passed.

**[Download Nocturne 0.5.7.149 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42538445086/artifacts/13639858515).** Adds Leela’s adjustable Search speed limit under Advanced, defaulting to 3,000 nodes/s to reduce GPU work. Increase or lower the limit, or choose Unlimited. Windows tests, packaging, startup and live database checks passed.

**[Download Nocturne 0.5.7.148 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42452924625/artifacts/13606302610).** Game Review adds previous/next/biggest mistake navigation, player mistake and blunder counts, estimated chance loss per move, and a clearer engine continuation explanation. Windows tests, packaging, startup and live database checks passed.

**[Download Nocturne 0.5.7.147 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42449826143/artifacts/13605645792).** Improves checkpoint capture using raw engine output, adds optional slower capture and tactic ply settings, and shows depths and retained candidates in snapshots. History controls share the heading row with spacing for Maia. Windows validation and packaging passed. See the [analysis history guide](docs/ANALYSIS_HISTORY.md).

**[Download Nocturne 0.5.7.146 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42447778909/artifacts/13604492263).** Optional Analysis history below STOCKFISH captures 1M, 2M, 4M and successive doubling checkpoints, with interactive previews and ranked or fixed-move views. Find tactics scans the first four moves per line only after analysis stops, identifying patterns and possible sacrifices without claiming engine verification. Checkpoints are kept in memory for this session. Windows tests, packaging, startup and live database checks passed. See the [analysis history guide](docs/ANALYSIS_HISTORY.md).

**[Download Nocturne 0.5.7.145 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42446123966/artifacts/13603412436).** Leela advanced-setting explanations appear on their labels, keeping value fields clear; Switch, Follow board and Enabled controls retain their own tooltips. Windows validation and packaging passed.

**[Download Nocturne 0.5.7.144 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42444262975/artifacts/13601969889).** Leela can follow the board orientation when flipped, with an option in Advanced to disable it. Advanced Leela settings now include explanatory tooltips. Windows validation and packaging passed.

**[Download Nocturne 0.5.7.143 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42443213354/artifacts/13601774536).** Maia background caching yields to Leela searches, resumes automatically when they finish, works forward along the selected line and wraps back to earlier positions. Completed predictions remain cached when navigating away. Windows validation and packaging passed.

**[Download Nocturne 0.5.7.142 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42411467032/artifacts/13589902201).** Keeps the previous analysis line visible while navigating forward through matching moves, including multi-move jumps, and clears it after a divergence. Full Windows tests, packaging, startup and live database checks passed.

**[Download Nocturne 0.5.7.141 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42359190648/artifacts/13569053113).** Stockfish Hash now treats your setting as a maximum, reducing its allocation when RAM is busy and growing it on later searches as memory becomes available. The Hash menu shows the maximum and current allocation. Windows tests, packaging and startup checks passed.

**[Download Nocturne 0.5.7.140 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42317940397/artifacts/13551713120).** Faster study navigation reuses the Game Line document; engine variation formatting and board previews avoid repeated position synchronization. Engine output no longer wakes an idle timer. Full Windows validation, packaging and packaged startup checks passed. See the [performance follow-up](docs/audits/performance-followup.md).

**[Download Nocturne 0.5.7.139 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/42154153067/artifacts/13473864289).** Adds a scrollable board symbol guide and menu explanations after a short hover. Caches rendered pieces and skips unchanged graph, rating-chart and Maia probability updates. Windows validation, full tests, packaging and packaged startup checks passed. See the [performance review](docs/audits/performance-139.md).

Build 139 was rebuilt successfully on November 5, 2026. It remains unsigned: rebuilding does not resolve Windows Smart App Control publisher-trust blocks. [Earlier 139 build](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41984365767/artifacts/13396000935).

**[Download Nocturne 0.5.7.138 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41727581875/artifacts/13275966495).** Keeps configured MultiPV lines visible during self-play and preserves the played line’s continuation while fresh analysis starts. Windows validation, full tests and packaging passed.

**[Download Nocturne 0.5.7.137 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41403412255/artifacts/13122732228).** Remembers the selected opening database, defaults to Lichess Masters when a token is present and no source was explicitly selected, and falls back to ChessDB when no token is available.

**[0.5.7.136 Windows build](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41384085708)** is running. It groups the top-level menus and adds Special Positions actions to the saved-games window.

**[Download Nocturne 0.5.7.135 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41381710296/artifacts/13112879166).** Adds named PGN saves to the Special Positions folder. Windows validation and packaged startup checks passed.

**[Download Nocturne 0.5.7.134 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41343139913/artifacts/13098347219).** Adds the combined Maia and Leela display, Maia-only WDL probabilities in the Stockfish column, saved Lichess token support, and a 20-second default Leela time limit. Windows validation and packaged startup checks passed.

**[Download 0.5.7.133 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41248111096/artifacts/13060061977).** Adds a combined Maia and Leela analysis view, optional exclusive engine selection in Details, and keeps Maia probabilities in the Stockfish candidate column. Windows validation and packaged startup checks passed. See the [Leela guide](docs/LEELA.md).

**[Download 0.5.7.130 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41176494213/artifacts/13033093018).** Adds automatic discrete Radeon selection and DirectML adapter name/index/VRAM in Leela Advanced, plus Time, Nodes and Unlimited search modes. Node searches have no hidden time/depth cap. Local limit/selection checks, Windows suite and packaged startup checks passed. See the [Leela guide](docs/LEELA.md).

**[Download 0.5.7.129 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41175084710/artifacts/13032711182).** Fresh 0.5.7.127-based Leela integration with Stockfish-style candidate lines, figurines, hover-board previews, clickable variations, numerical Leela evaluations alongside WDL, and reported depth, selective depth, nodes and nodes/second. Windows suite, Leela renderer test, packaged startup and live database checks passed. This build is unsigned; rebuilding does not guarantee Smart App Control approval. See the [Leela guide](docs/LEELA.md).

**[Download 0.5.7.128 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41166910840/artifacts/13029776159).** Adds optional Leela WDL contempt analysis beside Maia, with automatic Windows DirectML setup, adjustable matchup ratings, a White/Black perspective switch, WDL candidates and board rods. Enable Leela WDL to download the latest stable Lc0 and BT4 network on first use. See the [Leela setup and controls guide](docs/LEELA.md). Windows tests, packaged startup and live database checks passed; actual Radeon GPU execution has not been tested on the build runner. Version 0.5.7.127 below remains the pre-Leela build.

**[Download 0.5.7.127 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41162777220/artifacts/13027483585).** Keeps top menus open when clicking checkable settings. Windows tests and packaged startup checks passed.

**[Download 0.5.7.126 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41158981263/artifacts/13026163252).** Clicking the checkmark area of a top-menu setting toggles it while keeping the menu open. Windows tests and packaged startup checks passed.

**[Download 0.5.7.124 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41144258473/artifacts/13019119123).** Adds optional Stockfish arrow colors based on eval loss from the best move. Green and yellow loss thresholds are adjustable under Display → Stockfish arrows by eval loss; defaults are 0.20 and 0.50 pawns. Windows tests, packaged startup and live database checks passed.

**[Download 0.5.7.123 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41137715519/artifacts/13017721130).** Adds spacing to the vertical Maia eval label. Windows build and packaged startup check passed.

**[Download 0.5.7.122 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41134803588/artifacts/13017027521).** Adds a vertical Maia evaluation label and independent Display toggles for the label and bar. Hover the bar for outcome details. Windows tests, packaged app and worker checks, and live database checks passed.

**[Download 0.5.7.121 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41083572355/artifacts/12991186647).** Adds the Neo piece style alongside Nibbler and Lichess. Neo artwork is resampled from 150-pixel source images. Windows tests, packaged app and worker checks, and live database checks passed.

**[Download 0.5.7.120 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/41016423509/artifacts/12960400536).** The piece-style picker now offers only Nibbler and Lichess. Existing Cburnett preferences migrate to Lichess, and the retired Original style switches to Nibbler. Windows lint, full tests, packaged app/worker checks and live database checks passed; artifact SHA-256: `36e4e16624fad03332660dbfadbcec88a161e7d3eb500769e5b921016a8bceff`.

**[Download 0.5.7.119 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40795672640/artifacts/12863349545).** Fixes duplicate/blank candidate controls and honors the five-row Display option. Stockfish move clicks prioritize board updates, cached analysis and arrows, while secondary panels wait for a short pause in input. The first recommendation per search rank bypasses the 80 ms update batch; subsequent updates remain batched. Move-triggered saves are deferred to autosave or close. Windows tests and packaged app/worker checks passed; artifact SHA-256: `a10da44528c4cbedd453347b8dac512f2aac8f003e4bba5df5609178a298d8fd`.

**[Download 0.5.7.118 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40792075856/artifacts/12861973938).** Speeds up score/depth updates, board copying, move-link hit detection, and opening-database scan preparation, and removes stopped-clock UI refreshes. Includes a [performance review and reproducible measurements](docs/audits/performance-0.5.7.118.md). Windows tests and packaged app/worker checks passed; artifact SHA-256: `7822c230db2f5ff59296d6a3e8a8c82253b12d7193cf82907c2bcc5498bb4535`.

**[Download 0.5.7.117 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40787302696/artifacts/12860531292).** Fixes the collapsed Game Moves startup layout, adds depth tooltips, and offers an option to keep five Stockfish rows visible. Windows validation and packaged app/worker checks passed; artifact SHA-256: `d8299cc677443fca2d3061fa8f26dd3baf5a7527598357bca073e6067eeed100`.

**[Download 0.5.7.116 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40775848838/artifacts/12854588788).** Matches the Maia move count to MultiPV and gives Moves by Rating space when unused candidate rows are hidden. Candidate layout updates no longer disturb active hover previews. Windows validation and packaged app/worker checks passed; artifact SHA-256: `83c8fba60f95a9688ec690ee62aa1bea7434e35c0032af9a66a2910403f07088`.

**[Download 0.5.7.115 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40755827078/artifacts/12845014018).** Applies the selected muted colors to retained Stockfish analysis: light blue for evaluations/depth, gray for White moves, and warm gray for Black moves. Windows validation passed; artifact SHA-256: `8659a618a1d423330fdf5dc5676a4acb6f5c476669794b7f258270403c7db618`.

**[Download 0.5.7.114 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40724102551/artifacts/12832323296).** Optimizes repeated Stockfish variation validation and GUI updates, loads PGN editor text on demand, caches Blunder Meter results, and defers Maia cache writes. Windows validation: 337 tests, 5 skipped; packaged app and worker checks passed.

**[Download 0.5.7.113 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40651905535/artifacts/12799569176).** Searches your selected MultiPV count and retains displaced candidates in gray with their full variations and compact depth labels. Returning candidates become live without duplicates. Windows suite: 333 tests, 5 skipped; packaged app/worker and live database checks passed.

**[Download 0.5.7.111 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40649544805/artifacts/12799532618).** Retains full candidate variations for MultiPV 1–4 and shows compact depth labels with tooltips.

**[Download 0.5.7.110 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40647988211/artifacts/12797539525).** Infers unlisted moves as blunders when an assessed blunder is present.

**[Download 0.5.7.109 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40647572147/artifacts/12797569245).** Reserves five candidate rows for MultiPV 1–4 and shows retained-line depths.

**[Download 0.5.7.107 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40646091276/artifacts/12797971562).** Keeps previous Blunder Meter results visible while new analysis loads.

**[Download 0.5.7.106 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40645754555/artifacts/12797268387).** Reclaims space when Game Moves is collapsed.

**[Download 0.5.7.105 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40644476972/artifacts/12796689265).** Prioritizes board and Stockfish updates, with secondary panels updated less often.

These GitHub Actions artifacts expire on November 27, 2026. GitHub may require you to sign in to download them. Builds 0.5.7.104 and 0.5.7.108 did not produce downloadable artifacts.

**[Download 0.5.7.103 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40642607665/artifacts/12796491839): clickable Maia destinations and less GUI work.** Click a visible Maia circle/destination to play its move, including when Stockfish or another recorded move shares that square. Manual source selection still works. Analysis updates reuse legal moves and assessments, skip unchanged meter content and avoid redundant styling/repaints. Windows validation: 326 tests, 5 skipped; packaged app/worker and live database checks passed.

**[Download 0.5.7.102 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40640944562/artifacts/12795637991): earlier best-move rows and 15 threads.** MultiPV 1–4 can fill spare rows with previous best moves, up to five displayed lines. Retained lines are gray and show their original depth after the evaluation; they support previews and copying without affecting live engine metrics. Windows validation: 318 tests, 5 skipped; packaged app/worker and live database checks passed.

**[Download 0.5.7.101 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40639680327/artifacts/12795201799): visible move-loss detail, reliable header clicks and a notes toggle.** Selected-move probability/loss text now shares the meter's compact coverage row and fits without scrolling at its default height. Collapsed Game Moves hides its stretched navigation buttons so clicks reach the header and reopen it. Display → Show Game Line notes controls note visibility while preserving stored/exported PGNs. Windows tests and packaged app/worker checks passed.

**[Download 0.5.7.100 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40636821534/artifacts/12794380955): PGN notes and compact bottom controls.** The Blunder Meter move selector now shares the percentage-strip row. Click a collapsed Game Moves strip to open it; clicking the open strip does not collapse it. Right-click a Game Line move → Edit PGN note… or press Ctrl+M: notes appear in Game Line and exports while staying hidden from the bottom strip. Idle status space and the analysis bottom margin are removed; active status messages use a compact line. Narrow analysis content now fits its viewport. Windows tests and packaged app/worker checks passed.

**[Download 0.5.7.99 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40624618214/artifacts/12788723740): alignment, labels and panel resizing fixes.** Maia percentage badges share a fixed column; rating-chart buttons and curve labels reserve room for their full move names, including long castling. Empty database results shrink downward and give space to Game Line. Collapsed Game Moves reopens by dragging its divider upward, including after Arrange/Reset Layout. Full Windows tests and packaged app/worker checks passed.

**[Download 0.5.7.98 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40619784631/artifacts/12787250940): fresh 0.95-based integration of the 0.96/0.97 layout changes.** Started from the 0.5.7.95 source integration, reapplied the revised columns, full-chart priority, compact four-column scrolling Blunder Meter, and right-side evaluation history, then built a new Windows package with version 0.5.7.98. Full Windows tests and packaged app/worker checks passed. This remains an unsigned build; the rebuild does not establish Windows signing or reputation.

**[Download 0.5.7.97 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40615829278/artifacts/12785326902): full chart visibility and a compact meter.** Stockfish and the complete rating chart/legend take priority over Blunder Meter. The meter uses four horizontal categories (Best, OK, Blunders, Not evaluated), is capped at 180px, and scrolls independently. The evaluation history graph is now the bottom section of the right column, below the database explorer. Updated defaults apply once to saved arrangements. Windows validation and packaged app/worker checks passed.

**[Download 0.5.7.96 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40612186187/artifacts/12783329678): reorganized analysis columns.** The middle column contains Stockfish/Maia analysis, Moves by Rating, then Blunder Meter. Game Line and the database explorer occupy the right column. Move Map has been removed, and the previous chart/Game Line swap option is retired. The new default replaces the old saved panel arrangement once; subsequent custom arrangements can be saved normally. Full Windows tests and packaged app/worker checks passed.

**[Download 0.5.7.95 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40596239332/artifacts/12776187578): compact Details and clearer board roles.** Maia moves shown and Calculate ratings share one row with matching field heights and a centered “to”; narrow panels stack the controls. Stockfish now uses Lichess-style arrows (blue for its best move, gray for other candidates). Maia uses numbered rods/circles only for probabilities above 10%, colored to match Moves by Rating. Circle numbers are Maia likelihood ranks. The board guide and overlay menu explain the new mapping. Full Windows tests and packaged app/worker checks passed.

**[Download 0.5.7.94 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40570617290/artifacts/12763759470): uninterrupted analysis at the node limit.** Ordinary analysis and auto-eval now start one continuous Stockfish search. Nocturne monitors the configured limit and sends Stop only after that limit has been reached and every requested variation has at least three plies, allowing shorter game-ending lines. Depth and nodes stay within the same search; the previous stop-and-research path has been removed. Window cleanup also cancels delayed callbacks and checks widget lifetime. Full Windows validation and packaged app/worker checks passed.

**[Download 0.5.7.93 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40442741272/artifacts/12707293241): complete short Stockfish variations and adjustable analysis text.** After a configured analysis limit is reached, Stockfish continues when a requested PV has fewer than three plies, until all requested lines reach three plies or a game-ending position. The continuation reuses the current engine/hash and cancels on Stop or navigation. Variation text and piece symbols start 20% larger; Display → Stockfish variation text size provides a saved 0–100% increase slider. Deferred candidate layout callbacks now cancel when their panel is destroyed. Windows tests and packaged application/worker checks passed.

**[Download 0.5.7.92 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40413308005/artifacts/12693529587): continuous previews, rating computation bounds and blue top-Maia arrow.** Stockfish row gaps and bottom PGN spaces retain previews. Details → Calculate ratings restricts foreground sweeps and GPU prefetch to saved bounds (default 600–3000). Maia’s most likely eligible move uses Lichess pale blue; the others stay gray. The board guide has an immediate hover hint and expanded explanations. The bottom divider can drag-collapse Game Moves, and the Maia row limit is a separate numeric box. All 297 Windows tests (5 skipped), packaging and worker checks passed.

**[Download 0.5.7.91 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40407442538/artifacts/12690793804): continuous variation previews and pane controls.** Stockfish move spacing now retains the preview between adjacent moves. The Maia table defaults to five rows, configurable under Details. Game Moves can collapse to a reopen strip, and a visible draggable divider resizes Stockfish against Game Line or the swapped rating chart. Full Windows tests and packaged checks passed.

**[Download 0.5.7.90 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40401079661/artifacts/12689602556): Stockfish CPU budget.** Engine → Stockfish CPU budget caps the external engine at 10%, 25%, 50% or 75% of total CPU capacity, independently of Threads. Unrestricted remains the default. Changes apply live and the choice persists. See the [CPU budget guide](docs/CPU_BUDGET.md). Full Windows tests, native job-object verification and packaged checks passed.

**[Download 0.5.7.89 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40366879677/artifacts/12670987454): Maia layout and discoverability.** Display → Swap Moves by Rating and Game Line exchanges those sections. The Maia toggle reports the loaded move count; an amber Database token row flags a missing session token. A ? beside Flip/Copy FEN explains board symbols. Engine Threads includes 3. Full Windows tests and packaged checks passed.

**[Download 0.5.7.88 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40363857280/artifacts/12670386014): Lichess-style Maia arrows.** Maia moves strictly above 10% use transparent pale-gray arrows matching the supplied Lichess SVG brush: #4a4a4a at 40% opacity, round shafts and triangular heads. Stockfish rods and numbered badges retain their style. Full Windows tests and packaged checks passed.

**[Download 0.5.7.87 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40277516019/artifacts/12630729307): compact analysis header.** All human moves and an expandable Details arrow occupy the top right. Search statistics sit beside the main evaluation; repeated evaluation text is removed. Details reveals engine, GPU and Syzygy status. Full Windows tests and packaged checks passed.

**[Download 0.5.7.86 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40275855138/artifacts/12630945556): faster analysis updates.** Maia move names are reused within a position, unchanged policy tables keep their cells, and history move numbers no longer require replaying the game. See the [performance notes](docs/audits/0.5.7.86.md).

**[Download 0.5.7.85 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40273139223/artifacts/12628584327): promote a Game Line variation from its context menu. Right-click an alternate move to make its line the mainline while keeping the previous mainline as an alternative, or promote it and delete the previous mainline.** Full Windows tests and packaged smoke checks passed. The artifact expires November 25, 2026.

**[Download 0.5.7.84 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40270943009/artifacts/12628642792): interactive saved-game preview and a compact empty explorer.** In the Saved PGNs dialog, click a move or use the mouse wheel to preview that mainline position; clicking blank space returns the board to the ending position. The preview opens at the ending position. The database explorer collapses to a small header and message when no games match. Full Windows tests and packaged smoke checks passed. The artifact expires November 25, 2026.

**[Download 0.5.7.83 for Windows (unsigned, x64)](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40268790525/artifacts/12627083667): calmer autosaving.** Move and analysis saves are coalesced to at most once per minute; settings save when changed. Closing the app and importing a PGN save immediately. Full Windows tests and packaged smoke checks passed. Maia is suspended during F11 self-play. The artifact expires November 25, 2026.

**[0.5.7.82](https://github.com/understandingothers789-pixel/nocturne-chess/actions/workflows/windows.yml): Maia and hardware defaults.** Maia predictions now cover 600–3000 Elo in 200-point steps, and the outcome rail shows White's expected score including half the draw rate. GPU-equipped systems default Stockfish Hash to 8 GB unless a custom value is set. The Database menu highlights a missing Lichess token after an authentication response. F11 engine self-play stops Maia inference and restores it when self-play ends.

**[0.5.7.81](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40263779061/artifacts/12625279239): Lichess notation throughout analysis and subtle practical-risk highlights.** Stockfish variations and Maia insight labels use Lichess piece glyphs; the bottom Game Moves PGN remains standard SAN. In the Game Line, a played blunder is softly highlighted when the position is under four pawns and Maia's green Best moves share is below 50%. Windows lint, tests, packaging and smoke checks passed.

**[0.5.7.80](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40260420653/artifacts/12623529006): bug fixes and performance review.** Fixes rapid Maia navigation/retry races and stale worker output. Prefetch histories are lazy, cached scanning is bounded, and background cache writes are coalesced. Unchanged preferences avoid SQLite updates; Python packages include the notation font. Full local and Windows suites and packaged checks passed. See the [audit report](docs/audits/0.5.7.80.md) for evidence and hardware limits.

**[0.5.7.79](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40259228794/artifacts/12624361797): GPU prefetch for the selected variation.** When Stockfish and foreground Maia are idle, the existing GPU worker fills rating sweeps and outcomes for successive positions on the selected continuation. Work runs in batches of at most two ratings, yielding between batches. Navigation and rating changes replace queued work; in-flight results are cached silently under their original position history and never overwrite current UI data. CPU inference does not prefetch. Uncached positions show calculating. Focused queue tests and Windows packaged checks passed; physical NVIDIA/AMD execution was not available in the build environment.

**[0.5.7.78](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40257515627/artifacts/12622829261): Lichess’s actual notation symbols.** Game Line uses the bundled Lichess/pgn4web chess notation font instead of board-piece SVGs. Glyph outlines are unchanged; only the font container and family name changed for native Qt loading. Attribution, licenses and editable font source are included. Instant board movement and variation layout are retained.

**[0.5.7.77](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40255877979/artifacts/12623265326): show board moves before side-panel work.** Direct board moves paint immediately without slide animation, before history rendering and persistence. Candidate rows retain their widgets across position changes to avoid layout churn, and Game Line piece icons are rendered once and reused. Move validation, saves and engine restart remain intact. In a local branching-study sample, first board paint began about 4 ms into the move handler; this is not a Windows performance guarantee.

**[0.5.7.76](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40254481071/artifacts/12622157517): clear vector piece icons and a Maia outcome rail.** Game Line uses high-resolution Cburnett piece shapes instead of font glyphs. A bar along the left edge of the insight cards shows Maia’s White win / draw / Black win probabilities from its actual value head, at the selected rating. The number is White’s win probability; hover for all outcomes and expected score. Predictions remain in White’s perspective on either turn.

**[0.5.7.75](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40251984062/artifacts/12621488272): a softer, more readable Game Line.** Chess-piece symbols replace SAN piece letters in the display, with muted teal guides, softer variation backgrounds and refined text spacing. Copied PGN retains standard notation.

**[0.5.7.74](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40249391355/artifacts/12619414024): compact, horizontal subvariations.** Consecutive variation moves flow across the panel and wrap naturally, with smaller text for nested branches and connected guides at forks. The main line retains paired White/Black rows and saved evaluations. Variation evaluations are available on hover; move clicking, previews and list scrolling remain available.

![Horizontal subvariations](docs/previews/inline-variations-74.png)

*Preview evaluations are illustrative fixtures.*

**[0.5.7.73](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40241682337/artifacts/12617480888): connected Game Line branches.** Continuous guide rails and short branch ticks replace repeated tree characters. Nested variations form clear groups, with move numbers in a separate gutter and saved evaluations beside the moves. Scrolling, move selection and bottom PGN notation retain their behavior.

![Connected Game Line variation guides](docs/previews/connected-line-73.png)

*Preview evaluations are illustrative fixtures.*

**[0.5.7.72](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40235451683/artifacts/12614669113): a structured, scrollable Game Line and stable analysis spacing.** Game Line uses paired White/Black move rows, saved evaluations, indented variations and a highlighted current move. Its wheel scrolls the list; board and bottom PGN scrolling retain game navigation, and the bottom PGN retains parentheses. Score refreshes are throttled and preserve the reader's scroll position. Empty positions retain blank MultiPV slots. Maia arrow tips now stop 25% inside the destination square. View the [Game Line close-up](docs/previews/structured-line-72.png) and [full UI preview](docs/previews/structured-ui-72.png); preview evaluations/policies are illustrative fixtures. Windows validation and packaged checks passed. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`.

**[0.5.7.71](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40231319289/artifacts/12613183048): instant placement, clear arrow tips and richer human-move previews.** All human moves now shows Move, Stockfish eval and Maia probability. Hover the Move column and scroll to step through an available Stockfish PV on a small board; unsupported moves show a brief message. Move animations default off, including old profiles. Graph-label tooltips follow their actual labels. Maia tips stop 5% inside the target square rather than at Stockfish's center badge. Cards now read 01 Moves by Rating, 02 Blunder Meter, 03 Move Map. See the [table preview](docs/previews/all-human-moves-71.png), [arrow preview](docs/previews/edge-arrows-71.png), and [practical-traps proposal](docs/PRACTICAL_TRAPS_PROPOSAL.md). Preview probabilities/evaluations are illustrative fixtures. Traps are not implemented; Move Map starts no extra searches. Windows validation and packaged checks passed. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`.

**[0.5.7.70](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40220827750/artifacts/12608823670): label rating curves directly and distinguish Maia arrows.** Moves by Rating now labels every visible curve on the graph, using spaced endpoint labels and connector lines for clustered probabilities. Legend buttons remain available below. Maia arrows have wider shafts, larger heads, stronger opacity and a dark outline, while Stockfish retains slim rods and numbered circles. Move Map is unchanged pending replacement ideas. View the [native UI preview](docs/previews/labels-arrows-70.png) and [five-curve label preview](docs/previews/rating-labels-70.png); all preview probabilities/evaluations are illustrative fixtures. Windows validation and packaged checks passed. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`.

**[0.5.7.69](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40165599725/artifacts/12587654302): cleaner Stockfish and Maia board overlays.** Stockfish candidates now use rods and numbered endpoint circles, without arrowheads. Shared moves add just the broad Maia arrow; Maia-only moves retain their arrow. Older saved Stockfish styles receive the same rendering. View the actual Qt [Italian Game preview](docs/previews/markers-italian.png) and [Queen's Gambit preview](docs/previews/markers-queens-gambit.png) before downloading. Preview evaluations, policies and curves are explicitly labelled illustrative fixtures, not measured engine analysis. Windows validation and packaged checks passed. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`.

**[0.5.7.68](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40163916477/artifacts/12587343828): automatic GPU setup and persistent reuse.** Maia's Auto mode starts setup automatically when its GPU runtime is missing and reuses a ready installation across launches and app updates. A failed setup is remembered to prevent repeated downloads; select Auto again to retry. CPU only skips setup. Existing working ROCm installations are reused without another download. Fresh setup still needs Python 3.12 x64 and compatible graphics drivers. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`.

**[0.5.7.67](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40162129568/artifacts/12587410656): optional NVIDIA CUDA and AMD ROCm acceleration.** Engine → Maia-3 79M → Inference device now offers Auto, CPU only and optional GPU setup. Setup detects NVIDIA/AMD, installs an isolated runtime, and verifies actual Maia inference before enabling it. AMD uses native ROCm 7.2.1 (supported GPU and driver 26.2.2 required), not DirectML. Setup needs Python 3.12 x64 and a potentially multi-GB download. The bundled CPU worker remains available; the status reports the active device or cached results. Physical GPU performance was not measured in CI. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`. See the [Maia GPU guide](docs/MAIA.md#optional-gpu-acceleration-05767).

**[0.5.7.66](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40161107406/artifacts/12586302514): clearer Moves by Rating.** Fixed unintended solid polygon fills, with transparent shading and a taller chart.

**[0.5.7.65](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40159206059/artifacts/12584999426): use the full analysis workspace.** Analysis and Maia panels now fill the available width, including Arrange mode.

**[0.5.7.64](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40139154710/artifacts/12577408803): all likely Maia moves, colored by risk.** Board arrows now show every Maia move with more than a 10% chance, using the Blunder Meter’s green/yellow/red categories. Unsearched moves remain grey, and colors update with Stockfish results. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`.

**[0.5.7.63](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/40112710365/artifacts/12567695727): drag to adjust Maia rating.** Hold the rating field and move left or right to change Maia’s rating in 200 Elo steps. Click without dragging to open the rating list. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`.

**[0.5.7.62](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39903683180/artifacts/12480157328): a red–yellow–green Blunder Meter and a useful Move Map.** The Blunder Meter groups Maia's predicted human choices into Best moves, OK moves and Blunders, with unsearched choices in grey and their actual coverage preserved. The Move Map now plots human likelihood against Stockfish loss instead of duplicating the chessboard. Hover points for details or click to inspect a move without playing it. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. See the [Maia guide](docs/MAIA.md) and [build receipt](docs/BUILDING.md).

**[0.5.7.61](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39901174812/artifacts/12479113267): a clearer analysis studio.** A coordinated slate, teal and violet palette distinguishes Stockfish from Maia. Compact numbered insight cards, readable probability badges, a prominent evaluation and tighter controls improve scanning. Smaller windows keep the board useful and the Maia percentages visible; light mode receives matching contrast improvements. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.60](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39393552253/artifacts/12250662522): complete local Maia-3 79M integration with final mode and performance fixes.** Stockfish evaluations and PVs share rows with correctly matched Maia probabilities. The right column contains Moves by Rating, Move Map and the defined Blender Meter, with translucent Maia arrows alongside Stockfish markers. This build also prevents previous-position Maia overlays appearing in ordinary play and skips new rating sweeps while insights are hidden. The official model and CPU worker are bundled; no token or additional setup is needed. Earlier staged downloads remain below. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`. Windows tests, real-model checks and packaged smoke checks passed. See the [Maia guide](docs/MAIA.md) and [build receipt](docs/BUILDING.md).

**[0.5.7.59](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39392361779/artifacts/12249874525): complete Maia workspace with Blender Meter and board arrows.** The integrated Stockfish/Maia rows now sit beside exactly three insights: Moves by Rating, Move Map and Blender Meter. The meter shows both actual human likelihood and a defined relative Stockfish quality measure, with an adjustable Nocturne blend. Translucent violet Maia arrows coexist with the existing Stockfish rods and numbered circles. Display can hide insights; Engine controls rating, Maia enablement and arrow count. Existing Chess960 analysis keeps Stockfish without unsupported Maia predictions. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`. Windows tests, real-model checks and packaged smoke checks passed. See the [Maia guide](docs/MAIA.md) and [build receipt](docs/BUILDING.md).

**[0.5.7.58](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39391637062/artifacts/12249389717): Maia rating curves and synchronized move map.** The compact right-hand tools column adds actual 400–3000 rating predictions, clickable move legends, exact hover percentages and a selected-rating marker. A miniature move map follows the current position and rating. The existing PGN tree appears beneath the integrated analysis rows while the bottom notation strip remains available. This stage builds on .57; the Blender Meter and main-board Maia arrows arrive in .59. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`. Windows tests, real-model inference and packaged smoke checks passed. See the [build receipt](docs/BUILDING.md).

**[0.5.7.57](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39391107959/artifacts/12250550708): local Maia-3 79M beside Stockfish.** The Windows ZIP includes the official 79-million-parameter model and a separate CPU worker. Each Stockfish variation shows the Maia probability for that exact legal move. Select a Lichess blitz rating from 400–3000, or inspect the complete legal policy inside analysis. Predictions are cached locally; Stockfish remains independently controlled. This first stage adds the engine and integrated probabilities; later stages add the insights. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`. Windows tests, real-model checks and packaged worker smoke checks passed. See the [build receipt](docs/BUILDING.md).

**[0.5.7.56](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39386270667/artifacts/12247358413): fitted board and compact adjacent analysis columns.** The board container follows the square’s available height, removing oversized side margins. Analysis, database and graph stay in a compact neighboring column; spare desktop width stays on the far right for future panels. Existing two-sided dock layouts migrate, and the PGN keeps its full-width bottom row. Maia remains deferred. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. Windows tests, packaging and smoke checks passed. See the [build receipt](docs/BUILDING.md).

**[0.5.7.55](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39384231432/artifacts/12246168456): narrower analysis and database panel.** The entire panel now defaults to roughly half its previous width, showing around twelve compact moves per variation at typical desktop sizes. The divider remains adjustable, and full lines remain available through expansion and wheel preview. Both layout orientations stay responsive; Maia integration remains deferred. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. Windows tests, packaging and smoke checks passed. See the [build receipt](docs/BUILDING.md).

**[0.5.7.54](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39382171876/artifacts/12245757095): working variation arrows, compact moves and evaluations that stay visible.** Expansion arrows have a dedicated click area and expand only their own variation. Moves use natural single-space separation. Wheel browsing advances the preview board without scrolling the evaluation away; switching variations resets the old preview position, while engine updates within the same variation preserve your place. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. Windows tests, packaging and smoke checks passed. See the [build receipt](docs/BUILDING.md).

**[0.5.7.53](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39379180697/artifacts/12245120746): larger previews and cleaner variation rows.** The hover board is 50% larger per side and adapts to available space. Repeated depth/WDL/API detail rows are hidden by default so evaluations and moves line up closely; **Display → Detailed analysis statistics** restores them. Masters/Lichess outcome bars remain below the variations when **Database → Show database explorer** is enabled. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. Windows tests, packaging and smoke checks passed. See the [build receipt](docs/BUILDING.md).

**[0.5.7.52](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39376976412/artifacts/12243549117): one-line variations and small-board previews by default.** Every MultiPV candidate reserves one visible move row; its arrow expands only that variation. Hovering previews moves on the small board near your cursor and leaves the main board unchanged. Existing profiles adopt these defaults once, and later explicit choices are remembered. Toggle the cursor board in **Engine → Preview moves on a small board near cursor**. The larger redesign remains deferred. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. Windows tests, packaging and smoke checks passed. See the [build receipt](docs/BUILDING.md).

**[0.5.7.51](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39356660135/artifacts/12235643106): crisp game tabs and moves immediately after evaluation.** Moving tabs paint text directly instead of using Qt's cached drag bitmap. Rank numbers appear on the board's right edge in either orientation. Each variation begins with its evaluation followed immediately by its moves; depth and database details stay together below it. Focused rendering checks passed at 100%, 125% and 200% scaling; physical Windows text appearance still needs confirmation on your display. Windows tests, packaging and smoke checks passed. Extract the unsigned ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.50](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39355217766/artifacts/12234927567): basic engine fixes, with the redesign deferred.** The earlier interface is restored. Engine defaults remain normal **1 billion**, F12 **200 million** per position and F11 **10 million** per move, with independent reset actions. F12 shows live analysis; deliberate navigation or Escape stops automation. The larger Lichess-style redesign is saved separately. Extract the unsigned Windows ZIP and open `Nocturne/Nocturne.exe`. Windows tests, packaging and smoke checks passed. See the [release split](docs/RELEASE_SPLIT.md) and [build receipt](docs/BUILDING.md).

**[0.5.7.46](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39328994908/artifacts/12223857949): Copy PGN and clearer candidate copy actions.** Right-click the bottom Game Moves area to copy the current PGN. Candidate menus say **Copy SAN (this line)** and **Copy UCI (this line)**, and can copy the selected candidate as PGN. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.45](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39324878577/artifacts/12222670020): normal PGN imports and clearer candidate markers.** Pasted or opened PGNs return to Engine analysis with moves in the bottom Game Moves panel. Raw PGN is hidden by default, including for older profiles; Apply PGN and Load current have explanatory tooltips. Candidate markers use thicker rods, larger numbered circles, and yellow for moves at least half a pawn below the best reported score. Endpoint numbers stay readable where rods cross. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.44](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39322605181/artifacts/12221171754): subtler menus and reorderable game tabs.** The Database menu labels **Lichess Masters database (Recommended)**. Application menus use subtle alternating row shades. Drag the game tabs to change their visible order; the order is saved separately and does not alter game or PGN data. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.43](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39317000462/artifacts/12217972617): draggable panels and saved layouts.** Use **Display → Arrange panels** to drag, dock, stack as tabs or detach the board, analysis/PGN tools, game moves, database and graph. Resize with dividers or floating window edges and corners; the board stays square. **Done** locks placement. Your layout survives reopening; **Display → Reset layout** restores the classic view. Windows validation and packaging passed. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.42](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39312403418/artifacts/12216473704): separate cached database departures.** Masters, Lichess players and ChessDB keep their own gold move markers; hover to identify the database, including overlapping departures. Markers survive reopening a study. ChessDB distinguishes missing cloud analysis from missing games. ChessDB is selected by default without a token, and the gold tint is a little brighter with no underline. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.40](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39305070431/artifacts/12213946559): preview saved games.** Hover over or select a saved PGN to see its final main-line board position and the first six full moves. Windows validation and packaging passed. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.39](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39301723082/artifacts/12212705129): aligned analysis headers and a quieter book marker.** Each candidate’s score, depth, W/D/L, API win, frequency and database status share one row above its moves. The row wraps to fit the pane and keeps a consistent height across candidates. The out-of-book move uses a muted slate-blue gray tint, without bolding or an underline. Windows validation and packaging passed. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.36](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39296780043/artifacts/12209442411): automatic out-of-book highlighting.** With Masters statistics enabled and a session access token in use, the first PGN move that leaves the database is marked in Game Moves. Hover it for an Out of book tooltip. Coverage runs automatically; failed requests do not count as zero games. Windows validation and packaging passed. Extract the ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.35](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39211281773/artifacts/12168345473): durable analysis and optional snapshots.** Reopening restores saved
analysis paused. Interrupted F12 jobs resume at the unfinished position without
repeating completed positions. **Dev → Save analysis snapshots at node milestones**
is off by default; enable it for 1M, 2M, 5M, 10M, 20M, 50M, 100M, 200M, 500M,
1B, 2B, 5B, 10B and onward. **Dev → Compare saved analysis snapshots…** compares
two checkpoints side by side. Snapshots survive reopening and disabling capture;
a fresh Analyze clears the current position's history. Windows passed 229 tests
(5 optional skips), packaging, smoke and live database checks. Extract the unsigned
ZIP and open `Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md).

**[0.5.7.34](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39209125609/artifacts/12166893141): partial PVs, deeper review and position tools.** F12 keeps mixed-depth
and bound results at each candidate's actual depth. Suspected mistakes and
blunders get a deeper confirmation search; toggle this in **Analysis**.
**Tree → Bookmark this position… (Ctrl+B)** saves names and notes, and
**Tree → Position bookmarks** jumps to them. **Database → Find where this
line leaves the database** finds the first zero-game position and shows its
previous game count. Windows passed 224 tests (5 optional skips), packaging,
smoke and live database checks. Extract the unsigned ZIP and open
`Nocturne/Nocturne.exe`. See the [build receipt](docs/BUILDING.md) and
[implementation details and remaining ideas](docs/RECENT_COMMIT_REVIEW.md).

**[0.5.7.33](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39207032446/artifacts/12165844502): reviewed engine, cache and graph fixes.** F11 and F12
pause/resume from **Engine**. Normal node presets now enforce their caps and
Unlimited runs until halted. Saved MultiPV lines reload when revisiting
positions, including searches that finish with a Stockfish bound score. Graph
zoom and navigation use the same timeline, and Left-arrow rewinds resume the
main line. The Windows build passed 218 tests (5 optional skips), packaging,
smoke checks and live database checks. Extract the unsigned ZIP and open
`Nocturne/Nocturne.exe`. See the [review and five proposed improvements](docs/RECENT_COMMIT_REVIEW.md)
and [build receipt](docs/BUILDING.md).

**[0.5.7.31](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39198947442/artifacts/12163735077): a synced evaluation graph and separate engine node limits.** The
graph timeline follows the selected PGN position. Engine now has distinct
limits for normal analysis (1 billion nodes), auto-evaluation (200 million),
and self-play (10 million per move).

**[0.5.7.30](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39196589327/artifacts/12161284918): recorded move destinations and full engine details.** Smart Move
can now play the game's recorded next move by destination, even when it is
outside MultiPV. The engine status shows the full UCI name. **F11** starts
self-play from the current position (10 million nodes per move by default);
**F12** evaluates the line (200 million nodes per position). Normal analysis
defaults to 1 billion nodes. Returning from a variation to a shared main-line
position resumes the main line. Extract the unsigned ZIP and open
`Nocturne/Nocturne.exe`. See the [Windows build receipt](docs/BUILDING.md) for
validation details and the checksum.

**[0.5.7.28](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39191809527/artifacts/12159804179): compact analysis by default.** Expand all analysis lines is now
off by default, including for existing profiles that had an older saved value.
The global expand-all and small cursor-board preview settings are in the
**Engine** menu. Up to four candidate lines reserve three move rows, five or
more reserve two, and a candidate's arrow expands only that variation. Build
details will follow in the [Windows build receipt](docs/BUILDING.md).

**[0.5.7.26](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39188713970/artifacts/12158309732): evaluation-first telemetry and stable MultiPV rows.** The top
engine metrics now show the evaluation immediately before depth. With one to
four MultiPV lines selected, each compact variation stays within its three
reserved move rows as the engine updates; use that variation's arrow to reveal
its full line. Depth shows only its main value by default; use **Display → Show
selective depth (seldepth)** to include selective depth in candidate headers
and top telemetry. Extract the unsigned ZIP and launch `Nocturne/Nocturne.exe`.
See the
[build receipt](docs/BUILDING.md) for its checksum and Windows validation.

**0.5.7.25: clearer engine telemetry.** Depth shows only its main value by
default, while **Display → Show selective depth (seldepth)** reveals the
denominator. Depth, nodes and nodes per second have a restrained blue emphasis.

**0.5.7.24: steady wheel previews.** Scrolling through a candidate stays on
the selected ply while the pointer moves within the same move. Moving to a
different move switches back to hover preview. Download the unsigned
[Windows build](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39185429686/artifacts/12157744055)
and launch `Nocturne/Nocturne.exe` after extracting the ZIP.

**0.5.7.23: MultiPV-aware candidate rows.** One to four selected candidate
lines reserve three move rows by default; five or more reserve two. The arrow
at each row still expands only that candidate to its full engine line.

**0.5.7.22: stable wheel previews.** Scrolling through a candidate keeps the
selected ply and its current PV snapshot while the engine updates that same
root move. A new root move at that MultiPV rank resets the preview to the new
candidate.

**0.5.7.21: compact MultiPV with per-line expansion.** Each candidate reserves
two move rows by default, with an arrow at the end of the reserved rows to expand
only that candidate to its complete current engine line. Click again to collapse
it; other candidates remain compact. Expansion resets when the suggested first
move changes. The Dev menu can still expand all candidates together.
Database footers distinguish lookups that are still loading, completed
positions with no matching games, and service or connection errors.

**0.5.7.20: clearer MultiPV evaluation and depth.** The evaluation and depth
appear together above each principal variation; W/D/L, API win rate, frequency
and source information sit in a fixed footer below the reserved move lines.

**0.5.7.19: crisp Cburnett and future piece styles.** Cburnett uses the same
direct vector rendering as the Nibbler default. The renderer follows each
piece set's SVG viewBox without an extra inset; adding a licensed SVG set to the
piece registry automatically gives it the same antialiased high-DPI treatment.
All 36 pieces in the three styles are covered at 1×, 2× and 3×.
[Cburnett Qt capture](docs/cburnett-vector.png).

**0.5.7.18: sharp Nibbler-style pieces.** The default renders the matching
shaded Merida SVGs directly at device resolution instead of enlarging 240×240
PNGs. The silhouettes, gradients and padding retain the requested look on the
board, during dragging/animation, in settings, promotion icons and hover previews.
The original PNGs and source/license notices remain included.
[Light appearance with Grey board](docs/vector-studio-light.png).

**0.5.7.17: experimental small hover board.** Enable **Dev → Preview moves on a
small board near cursor**. History, database and MultiPV previews use a small
mouse-transparent board, keeping the main board at its selected position. It
copies your piece style, palette and orientation, follows the pointer and stays
inside the window/screen. Wheel previews and clicks use the frozen displayed
line; leaving, navigating, closing or disabling the option removes the preview.
The preference is remembered and starts off by default.
[Actual Qt cursor-board capture](docs/cursor-hover-preview.png), using explicitly
labelled simulator moves and fixture database counts.

**0.5.7.16: database statistics without the lower explorer panel.**
**Database → Show database explorer** only shows/hides the table. API win and
frequency continue to update in each MultiPV header, including after navigation.
Selecting Masters, Lichess players or ChessDB enables statistics without opening
the panel. **Enable database statistics** independently disables all lookups;
fresh installations still start offline. Saved database selections are retained on upgrade even with the panel hidden.
The separate statistics switch provides an explicit offline opt-out.

## Windows: download and open

Windows 0.5.7.23 build receipt and checksum: [docs/BUILDING.md](docs/BUILDING.md).
Extract All, then open **Nocturne/Nocturne.exe**. The executable is unsigned.
See the [build receipt](docs/BUILDING.md) and [development log](PROGRESS.md).

[Previous verified Windows 0.5.7.15](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39107769865/artifacts/12129033459)
remains available as a fallback.

**0.5.7.15: cumulative validation fixes.** Database requests now recheck their
monotonic dispatch deadline, guarding against early Windows timer delivery.
Game Review works through the whole game with the configured **per-position**
search time; there is no 10- or 20-second total review limit. The automated
six-move integration fixture permits 20 seconds for cold startup, all searches
and saved evidence; grading/completion assertions are unchanged.

This build includes all the separately committed appearance, pieces, graph and
spacing changes below. Native validation and packaging passed.

**0.5.7.14: denser move spacing.** Game history uses single spaces and tighter
line/panel spacing. Analysis keeps its text size and padded equal-width SAN
slots, with smaller gaps and modestly tighter rows—typically one or two extra columns,
depending on window width and DPI.
Three fixed PV rows, hover snapshots, colors and wheel navigation remain.
[Compact light appearance](docs/compact-studio-light.png).

This cumulative build includes the exact Nibbler pieces, blue API metrics,
10% last-move shading and dotted/compressed graph from separate commits.
The cumulative Windows 0.5.7.15 download above includes this spacing change.

**0.5.7.13: evaluation graph reference guides.** Dotted +1.00/−1.00 lines mark
one-pawn advantages, with a subtle equality baseline and labelled scale. Near
zero the vertical scale is linear; beyond ±1 pawn it compresses logarithmically.
The range expands smoothly to fit real samples with headroom. Mate sentinels sit
at the edges without flattening normal scores. Raw evaluations and hover values
remain unchanged. Graph zoom, middle-drag pan and click navigation are retained.

This is a separate version-labelled graph commit, following the pieces commit.
Validated in the cumulative 0.5.7.15 build; earlier changes remain included.

**0.5.7.12: the exact Nibbler piece set is now the default.** All twelve original
240×240 transparent PNGs are included, including the Black bishop and king needed
to complete the reference set. Board, drag animations, settings preview
and promotion choices use the same artwork. The upgrade selects Nibbler once;
later saved Cburnett/Original choices are respected. Choose in **Display → Board
appearance… → Piece style**; live preview and Cancel/Save still work.

This version also includes the blue evaluation/API/frequency headers and **10%**
last-move shading below. [Light appearance](docs/nibbler-pieces-light.png).
The cumulative Windows 0.5.7.15 download above includes this piece set.
Artwork sources/licenses: [Nibbler/Merida notice](licenses/NIBBLER-PIECES-NOTICE.txt).

**0.5.7.11: Nibbler-inspired analysis metrics.** Each suggested-line header now
uses blue for evaluation, API win percentage and move frequency; depth, W/D/L,
sample counts and source details remain neutral. Headers use the available width
and wrap with identical reserved heights, preserving hovered PV placements.

Enable a source under **Database** for statistics. **API win** is the actual win
percentage for the side to move after that candidate (draws remain in the sample,
not counted as half wins). **Freq** is the move's games divided by all games for
the position and selected database filters, not just the returned moves. Headers
show the move/position sample counts, source, and live/cached status. Missing data
shows a dash. ChessDB has a separate **DB White** score and no fabricated win or
frequency percentages. Engine W/D/L remains explicitly from White's perspective.

Last-move square shading is now **10%** brighter/darker, retaining each square's
own hue/saturation. Existing piece colors, thin hints and wheel controls remain.

The metrics-only 0.5.7.11 native build passed both full runs (167 passed/5 optional
skips each). The latest cumulative download above also includes the later changes.
[Light appearance with test statistics](docs/analysis-metrics-light.png).

**0.5.7.10: softer colors and wheel navigation.** White analysis moves use muted
ivory; Black moves a slightly darker warm tint. Saved game moves use soft blue.
Metadata uses restrained blue-gray instead of bright white. Candidate rods and
number circles are thinner/smaller. Last-move squares retain their own palette
hue/saturation with only a five-point HSV brightness shift, rather than yellow.

**Display → Wheel navigates game moves** enables previous/next navigation over
the board or Game Moves. **Display → Wheel previews analysis moves** steps through
the suggested line under the pointer without editing the game. Up goes backward,
down forward; leaving the line restores the real position. Both are on by default
and remembered. Hold **Shift** for normal scrolling. Trackpad deltas accumulate
into individual moves. Analysis previews freeze their displayed line until you leave.

[Download Windows 0.5.7.10](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39101008893/artifacts/12126636588).
Extract All, then open **Nocturne/Nocturne.exe**. Both native runs passed
164 tests with 5 optional skips; Ruff and both packaged launch checks passed.
Prior verified downloads remain below.
[Light appearance](docs/quiet-studio-light.png).

**0.5.7.9: easier-to-hit, aligned analysis moves.** Each suggested move uses an
identical padded slot, so `e4` and `Qxe4` occupy the same width. Three reserved
rows remain the default. **Dev → Expand analysis beyond three rows** lets each
candidate grow to show its entire engine line; this preference is remembered.
Board markers and subtle White/Black text colors are unchanged.

[Download Windows 0.5.7.9](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39100427444/artifacts/12126700388).
Extract All, then open **Nocturne/Nocturne.exe**. Both native suites passed
160 tests with 5 optional skips; Ruff and both frozen launch checks passed.
[Expanded-layout capture](docs/expanded-analysis.png).

The verified prior build is below.

**0.5.7.8: quieter analysis text.** The analysis panel has no numbered badges or
rank colors. Headings are neutral gray, and White/Black move text differs only
by a very subtle gray tint. The board's teal/green lines and numbered circles
are retained, along with stable three-line PV slots and hover previews.

[Download Windows 0.5.7.8](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39099441736/artifacts/12124934909).
Both native test runs passed 158 tests with 5 optional skips; packaged GUI/UCI
launch checks passed. [Light-mode capture](docs/subtle-analysis-light.png).
The earlier three builds below remain available as fallbacks.

**Download 3 · 0.5.7.7 includes all three changes.**
The bottom Game Moves strip shows move numbers and SAN, with variations and hover
navigation. Clock tags, comments and review metadata remain in saved/exported PGNs.
**Dev → Show raw PGN data** opens a separate read-only tab; it starts off by default.

| Windows download | Includes |
| --- | --- |
| [1 · 0.5.7.5](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39097285528/artifacts/12125655113) | Live settings previews |
| [2 · 0.5.7.6](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39097588959/artifacts/12125422408) | Previews + teal/green MultiPV |
| [3 · 0.5.7.7](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39098023371/artifacts/12125303892) | All above + clean moves and optional raw PGN |

All three builds passed native Windows tests twice and packaged launch checks.
GitHub sign-in is required. These are three cumulative source commits and three
separate builds. The latest passed 158 tests with 5 optional skips in each run.

![Actual Qt imported-clock PGN with clean Game Moves](docs/clean-game-moves.png)

**Download 2 · 0.5.7.6: reference-style MultiPV markers.**
The leading candidate uses teal, alternatives use green, and numbered circles
sit at the move destinations on thin connecting lines. Matching circle badges
and move colors connect board suggestions to the reserved MultiPV rows. Candidate
clicks keep choosing the highest-ranked move when destinations overlap.

![Real Qt app with five PVs; explicitly labelled protocol-simulator data](docs/reference-multipv.png)

**Download 1 · 0.5.7.5: live Studio appearance previews.**
Changing board palette, piece style, light/dark appearance, coordinates or overlays
previews immediately in the dialog and on your board. Save keeps the choices;
Cancel or closing the dialog restores the prior appearance. This older version
used Cburnett by default; 0.5.7.12 defaults to Nibbler, with Cburnett and Original
retained as optional styles.

![Real Qt Studio settings appearance preview](docs/studio-preview.png)

**0.5.7.4 shows clocks recorded in imported PGNs.**
The Display → Clocks option updates the board clock strip. Raw `[%clk]` and
`[%timestamp]` tags are kept in exported PGNs and the optional raw view, while
the Game Moves component shows moves only. Clock values follow the
selected variation. The previous 0.5.7.3 neutral interface, classic board colors,
and persistent clock toggle remain.
The default board is classic brown and cream, with a Grey option under
**Display → Board appearance… → Board palette**. Dark mode uses charcoal panels;
light mode uses neutral whites/greys. Move text, graphs, menus, highlights and the
application icon use the same neutral styling. The working Cburnett pieces and
fixed three-line MultiPV behavior are retained.
The previously verified 0.5.7.3 download is retained below as a fallback.
These remain unsigned developer builds; acceptance by the user's Windows setup
must be checked on that computer.

The three downloads above remain available separately for comparison and fallback.
The versioned workflow runs native tests and frozen GUI/UCI smoke checks before upload.
Extract the entire ZIP, open **Nocturne**, and double-click **Nocturne.exe**.
Keep its `_internal` folder beside the executable. Python is not required.
These are unsigned test builds; no batch/PowerShell launcher or security-policy
change is provided. The ZIP also includes the corresponding source archive.

[Working Windows 0.5.7.3 download](https://github.com/understandingothers789-pixel/nocturne-chess/actions/runs/39095336406/artifacts/12124810527) — retained as a fallback.

## Appearance and clocks

**Display → Clocks** shows/hides the clock portion and saves your choice. Analysis
has a compact White/Black strip above the board; Play uses the existing player
clocks. Hiding the display does not pause/reset a timed game or change its
position. Set a time control and increment through **File → New game…** in a
playing mode. Analysis pauses the game clocks; untimed games show ∞. Returning
to a saved game retains its time control and remaining times. Imported PGN clock
annotations (`[%clk]`) show the recorded time in the board clock strip at the selected position;
positions with no recorded value show an em dash.

![Native Play board portion: actual running local 5+2 game after e4](docs/clocks-play.png)

On upgrade, the old Forest default changes to Classic once. Other saved board
choices are retained; subsequent selections remain yours. Choose **Grey** for a
traditional grey board, or switch **Display → Light appearance** for a neutral
light interface. Older board palettes remain available as explicit choices.

## Your saved PGNs

Every save also writes a complete PGN in the **PGNs** folder beside the local
SQLite library. Copies include variations, comments and evaluation annotations.
Each study keeps its own file; starting/importing another game preserves previous
PGNs. Autosaves run every 15 seconds and at study changes/close. Repeated saves
update that study's file atomically and leave an unchanged PGN untouched.

Use **File → Saved PGNs / game library…** to reopen prior games, or **File → Open
saved PGN folder** to see the files in Windows Explorer. The folder lives in your
per-user Nocturne data directory, so keep it when upgrading the application.
Earlier library games are exported in the background on startup, without changing
your resume game. Corrupt library records are reported and retained. If a PGN
write fails, the SQLite save remains available and the status bar reports it.
Imported clock/timestamp comments are retained in PGNs. Live running-clock state
and engine profile settings remain in the library. The bottom Game Moves strip
keeps this metadata hidden; Dev → Show raw PGN data reveals the full read-only PGN.

![Saved PGNs and game library](docs/saved-pgn-library.png)

## Connect your Stockfish

1. **Engine → Choose engine… → Add executable…**. Select your existing engine.
2. Wait for the reported engine name/options, choose a profile name, then **OK**.
3. Use **Engine → MultiPV** to select analysis lines (presets or Custom). This
   works in both **Engine → Analysis limits → Continuous** and **Bounded**.
   **Set limits…** configures bounded depth/time/nodes. The display supports up to
   32 PVs, within the engine's advertised range.
4. **Analysis → Go/Halt** starts/stops analysis. Moving or navigating restarts the
   search on the new position while retaining the engine process/hash allocation.

**Engine → Threads**, **Hash**, and **MultiPV** contain the configuration controls.
Threads/Hash provide checked presets, custom values and engine defaults. Hash labels switch to GB at 1,024 MB
(1 GB); the Threads menu includes 14 when supported. Custom Hash input remains
in exact MB, with its conversion shown. Settings stay in the top Engine menu,
leaving the right pane for analysis. Threads/Hash save per engine profile;
MultiPV saves as an analysis preference. **Active engine** switches profiles. “Applied to engine” appears only after the engine acknowledges
its ready barrier; stopped analysis stays stopped when you change a setting.
During live analysis, changes stop the old search, apply settings, then resume on
the same process. Unsupported options are marked unavailable. Hash choices respect
both the engine's range and the current memory budget, accounting for an existing
hash allocation when resizing. A larger hash or more threads is not automatically
faster or stronger; benchmark your engine and hardware. Saved scores retain the
originating profile and acknowledged UCI settings, including resource defaults.

![Engine menu with direct resource controls; protocol test profile](docs/engine-menu.png)

Stockfish versions are not hardcoded. Options are discovered via `uci`, including
Threads, Hash, MultiPV, SyzygyPath, UCI_Chess960 and UCI_ShowWDL when advertised.
Other spin/check/string/combo/button options have a generic editor. Values respect
reported bounds; Hash also respects a conservative current memory budget. Custom
MB values are supported. Hardware presets for a Ryzen 9800X3D/32 GB are starting
points: 2 threads/256 MB, 6/1024, or 8/4096. Resource presets leave MultiPV unchanged. They are not benchmarks
or verified optima. Conventional Stockfish CPU analysis does not use the Radeon GPU.

No engine or table files are downloaded or bundled. **Choose Syzygy folder…** sends
its path to compatible engines; separate folders can be entered using `;` on Windows
in Settings or the engine's own SyzygyPath option. The external engine performs the
probes, and reported TB hits are displayed. Unsupported options are not fabricated.

## Online databases

![Actual Database menu](docs/database-menu.png)


![Actual Qt opening explorer with explicitly labelled cached test statistics](docs/opening-explorer.png)


Choose **Database → Masters database**, **Lichess players (Amateurs)**, or
**ChessDB · cloud analysis**.
The optional, resizable explorer opens beneath the engine's PV list. It follows
the live position; hovering a move previews it, and clicking inserts that move
as a variation while preserving existing continuations. Database moves are
ordered by game count, separately from engine rankings. Results show raw game
counts and a White / Draw / Black results bar, with an opening name when the
service supplies one. The explorer reserves room for the first five moves when
available. Scroll the table for more moves, or hover over a shortened opening
name to read it in full. These are historical results, not engine scores.

**Filters** on the explorer, or **Database → Lichess date and rating filters…**,
sets an inclusive month range. Click either date field to open a calendar,
or type the month. Choose **Lichess players** in the dialog to select rating
bands. The **↗** button in the explorer header opens the full game on Lichess
at the selected move. For large PGNs, Nocturne can omit annotations or open the
selected line and copy the full PGN. If the line itself exceeds Lichess’s link
limit, the arrow opens the linked game or current position and copies the PGN.
**Games** shows the samples
returned for the current position and filters, with players, ratings, the
played move, the result, and the date when available. Filter the list by played
move or sample type, or choose **Explorer filters…** to change the date and
rating settings. Select a game and choose **View on Lichess** to open it in
your browser at the position being explored. **Open in new tab** downloads
the PGN and opens it at the matching position in Nocturne.
The player endpoint aggregates rated Lichess games, including strong players.
The explorer supports standard chess.

The explorer starts disabled. When enabled, it sends the current position and
chosen filters to the selected online database, including the [Lichess opening explorer](https://lichess.org/api#tag/Opening-Explorer).
Without a session token, Nocturne starts with **ChessDB · cloud analysis**, which
needs no login. Entering a Lichess token switches from ChessDB to Masters;
clearing the token returns to ChessDB. The Lichess access token is stored
locally and used for authenticated explorer requests. Database lookup stays off
unless enabled.

With statistics enabled, coverage is checked in the selected database. Masters,
Lichess players and ChessDB save separate departure markers with the study.
Gold moves retain their source on hover, including all matching sources when
they share a departure. Lichess player filters have separate records. ChessDB
marks its first explicit `unknown` position as **No stored cloud analysis**;
this does not mean that no human has ever played the position. Checkmate,
stalemate, unscored moves and failed requests do not create departure markers.
Coverage results are cached for up to a day; the Database menu's coverage scan
can recheck a line using the position cache.

Lichess requires authentication. Use **Database → Create a Lichess access
token…**, create a personal token with no extra permissions, then paste it into
**Lichess access token…**. The masked token stays in memory for this session;
it is never written into settings, games, PGNs or cache. It is sent only to
`https://explorer.lichess.org`; cross-origin redirects cannot forward it.
**Clear session access token** removes it. Enter it again after restarting.

Close the panel with **×** or **Database → Show database explorer** to stop
requests. Engine analysis and local games work offline.

**ChessDB** uses its official JSON `queryall` API with learning disabled. It shows
known move scores and service notes, with scores oriented to White. Normal scores
are shown in pawns; large mate/tablebase encodings are labelled `DB` and retained
as raw codes, rather than guessing a mate distance. Unknown moves/positions are
explicit. These are remote analysis records, separate from local engine scores
and Lichess game statistics. Lichess speed/rating filters do not apply. A Lichess
token is never sent to ChessDB; no ChessDB login is needed.

Native HTTPS verification returned 29 legal ChessDB moves for the test opening.
Lichess confirmed its token requirement; authenticated live data still needs
verification with your own session token.

![Actual Qt ChessDB view with explicitly labelled cached test scores](docs/chessdb-explorer.png)

Up to 256 positions/filter combinations are cached in `opening-cache.sqlite3`
beside the game library. Cached data is fresh for 24 hours; older saved data is
clearly labelled when the network fails. Refresh requests new statistics. Requests
are debounced, limited to one active request and paced at least one second apart;
rate limits impose a cooldown of at least 60 seconds with no automatic retry loop.
Late replies cannot change a different position. Network failures never prevent
moving pieces or using the engine. Service availability and data coverage vary.

## Explore quickly

- **Analysis → Automation → Self-play by depth…** starts a separate
  self-play session with the selected UCI engine. Set the search depth and number
  of candidate lines in the dialog. The defaults are depth 50 and three lines. The
  engine's best move is played only after every required line has an exact score
  at the chosen depth or greater. When there are fewer legal moves, only those
  lines are required. Its evaluation is saved on the played move and appears
  in exported PGN. If the engine finishes early or fails to provide complete
  results, self-play pauses. F11 pauses and resumes this session. The existing
  node-limited F11 mode remains available.

- **Backspace** (or **Tree → Delete current line**) removes the selected move and
  its continuations in Analysis. It selects the next sibling, or the previous one
  when deleting the last sibling; without a sibling it returns to the parent. For
  `1.e4 e5 (1...Nf6)`, deleting `e5` displays `Nf6`. Root cannot be deleted.
  PGN/text editing keeps normal Backspace behavior. The edited study autosaves.

- **Smart Move** is enabled by default for every displayed MultiPV candidate.
  Click a destination square to play that candidate. If several candidates end
  on the same square, the highest-ranked one wins automatically. A fifth-ranked
  destination works just like the first; no extra setting or chooser is needed.
- A selected piece takes priority. Manual promotions still offer a piece chooser;
  clicking a recommended promotion uses that exact engine move. Every execution
  checks the live position and legal moves. Alt+1/2/3 execute those candidates.
- **Display → Board arrow layout** offers three Lichess presets. **Lichess**
  shows arrows alone, **Lichess · ranked** adds move ranks, and **Lichess · evaluation**
  adds signed Stockfish scores in the same colors. **Hogwarts Classic** puts
  Stockfish scores in circles along its arrows and shows ranks on Maia or Leela
  rods. In pair layouts, each color identifies a source. Stockfish shows a
  score such as `+2.63` or `-0.04`, from White's perspective, and Maia and Leela
  show ranks. Shared arrows display both labels.
- **Nibbler** displays compact Stockfish scores. **Nibbler · MultiPV** uses
  thin rods and rank circles for every available candidate in the selected
  MultiPV count. The leader is teal. Alternatives are green below 2 percentage
  points of expected-score loss, yellow from 2 to under 4, and red from 4 onward.
  The arrow preset tooltips explain which lines are shown and what their colors mean.
- Candidate rows show actual cp/mate/bound scores, depths, nodes and engine WDL
  where supplied. Scores and WDL are oriented to White. No cp-to-probability or
  Leela policy/visit statistics are invented. The evaluation bar uses a display
  scaling curve, not a claimed win probability.
- When a Stockfish or Leela preview shows the second move or later, right-click
  the line to open the position shown. Hover a move or use the wheel to choose
  the preview. At the first move or with no preview, right-click opens the usual
  line menu. Left-click opens the clicked move.
- Hover a PV/history move to preview its position. Leaving restores the live board
  without moving the analyzed position. Click a PV move to insert its prefix;
  right-click a line for **Insert line**, **Pin line**, **Copy SAN/UCI**, or
  **Analyze only this move** (`searchmoves`). Pinning freezes that row for the
  current position. Selecting MultiPV clears a move focus so the chosen count applies.
  **Analysis → Analyze all legal moves again** clears the focus.
- Changing a position invalidates every recommendation/preview. Engine stop waits
  for `bestmove` and an `isready` barrier before the next search. Diagnostics are
  available in the Engine menu; logs and output queues are bounded.

The default workspace is board left, a wide analysis pane on the right with the
graph at its foot, and game moves below. Each MultiPV rank reserves exactly two
text lines by default, even for a one-line PV, so updates do not push lower
candidates around. A per-line arrow expands just that candidate's full current PV;
the Dev menu can still expand all lines. Ranks reserve their places before results
arrive. A hovered PV keeps its displayed moves until you
leave it; the latest queued update then appears. Clicking uses the displayed
move, and navigation discards pending updates for the old position. Engine settings and per-line button bars occupy no
analysis space. The PGN tab bar appears when editing PGN and hides during analysis.
Splitters resize the panels; **Display → Analysis on the left** preserves the
previous layout. Light/dark palettes, coordinates, animations, overlay visibility,
branch arrows and compact/detailed statistics are configurable. Manual annotations
use right-click squares and right-drag arrows. Board images can be exported as PNG.

## Studies, PGN and Chess960

**File → Enter FEN / PGN…** accepts compact numbered scores copied from
Chessgames.com, such as `1.e4c52.Nf3d6`. Nocturne checks the recovered moves
for legality and exports standard PGN when you copy or save the game.

Paste PGN or FEN directly, edit PGN in the side tab, open files, or drop PGNs onto
the window. Multiple games open in separate study tabs and are saved to the library.
Ctrl+T opens a new tab. Rename studies from File; opening another study preserves
existing work. Up to 20 study IDs reopen; older games remain in the library.

Alternate moves preserve the original continuation. Nested branches, comments,
starting comments, NAGs, tags and standard `[%eval]` annotations round-trip.
**Tree → Edit comment / annotations…** edits the current node. Promote a line or
switch siblings using Tree. Comments containing literal `}` follow the PGN format's
restriction; do not expect a literal closing brace inside a brace comment to survive.
Single-import limits are 4 MB/20,000 nodes and 1,000 games.

**File → Set up position…** provides piece placement, erase, clear/reset, side to
move, castling and EP fields. Positions are validated before use. **New Chess960
position…** accepts a Scharnagl index 0–959. Chess960 uses rook-square UCI castling
and Shredder FEN rights; an engine must advertise UCI_Chess960 for analysis.
Rules and PGN handling use python-chess, with a small adapter for vector drawing.

Autosaves and settings use local SQLite in Qt's application data directory,
typically `%LOCALAPPDATA%/Nocturne/Nocturne Chess`. Corrupt records are reported,
not silently deleted. Back up the database while the app is closed.

## Game Review

Open **Analysis → Game Review…**, or click **Game Review** above the analysis lines.
Choose your engine, set seconds per search and click **Start review**. Reviewing is
optional and offline; it never changes the displayed board or overwrites variations.
The selected line includes its saved continuation even when you navigate backward.

The panel shows **White, Black and overall estimated accuracy**, counts of Best,
Excellent, Good, Inaccuracy, Mistake and Blunder, a progress indicator and a filter
for mistakes/inaccuracies. Click a row to see the position, suggested best move,
scores and achieved depths. **Show position before selected move** lets you try
another move using the normal branch-preserving board. Pause/resume/cancel keep
completed results. Opening the panel only displays results; Start runs the review.

![Game Review with explicitly labelled UCI simulator test scores](docs/game-review.png)

*These example grades are test data, not measured chess analysis.*

Accuracy is a **Nocturne estimate**, not the Chess.com/Lichess game score or a
percentage of objectively correct moves. It uses published score/accuracy curves
and the arithmetic mean of graded moves; partial reviews show their coverage and
provisional percentages. Each alternative is compared by a separate root
`searchmoves` search with the same depth/time/node limits. Different achieved
depths and engine estimates can change the result. Bound scores or wrong targeted
moves pause review rather than produce a grade. Mate outcomes are treated separately
from centipawns; mate distance is not graded. Full method and sources:
[docs/REVIEW.md](docs/REVIEW.md).

Results and engine evidence persist in the local library. PGN export includes
labels, accuracy estimates and evaluation annotations; PGN reimport retains these
as comments, but cannot recover full search evidence, so rerun review for a fresh
summary. Old cp-only reviews also need rerunning for the new accuracy metric.

**Analysis → Analyze entire line… (F12)** opens the same review with a time-budget
prompt. Bounded depth/node limits and Engine-menu Threads/Hash apply. Review uses
one PV per search without changing your normal MultiPV preference. **Back to
analysis** returns to the spacious analysis view; Go starts continuous analysis.
The graph uses White's perspective: click a sample to navigate, hover for its value,
wheel to zoom, middle-drag to pan, and double-click to reset the view.

**Ctrl+K** opens searchable commands. **Display → Keyboard shortcuts…** remaps
commands with duplicate-key conflict checking and JSON import/export.

## Build and validation

Python 3.12+, native PySide6; no browser or compiler is needed for source installation:

```sh
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pip install --no-deps --no-build-isolation -e .
.venv\Scripts\python.exe -m nocturne
```

Use the virtual environment's Python for these commands. [Windows build instructions](docs/BUILDING.md)
produce the windowed executable with PyInstaller. Runtime works offline after installation.

Executed validation is recorded in [PROGRESS.md](PROGRESS.md). The external protocol
simulator tests startup, advertised options, MultiPV, bounds, process reuse, stale
output, crash/timeout recovery, Smart Move, review and PGN export. It is not a
playing engine. Real Stockfish 19/development builds were not installed here, so
that real-engine verification remains outstanding; no strength or speed claim is made.

## Remaining work and comparison

[Nibbler research and comparison](docs/NIBBLER_RESEARCH.md) ·
[Acceptance checklist](docs/ANALYSIS_ROADMAP.md) · [Architecture](docs/ARCHITECTURE.md).

This is a usable analysis release, not a claim of full Nibbler parity. Remaining:
independent second-engine/split-board comparison; persistent cross-study analysis
cache/snapshots; rich tree collapse/search/bookmarks/delete/restore; study collections;
figurines and additional piece sets; WDL graph/scaling controls; arbitrary saved panel
layouts; calibrated/adaptive game review. Review pause state survives in-session;
completed evidence survives restart, but an active queue is not resumed automatically.
Each tab retains its study; only the selected tab is actively analyzed. Play/self-play
currently use the selected single engine profile. Full manual Windows interaction,
DPI/suspend behavior and actual Stockfish/large Syzygy collections remain unverified.

## Licenses

The combined analysis application is **GPL-3.0-or-later** because it uses
python-chess. See [COPYING](COPYING). Original Nocturne code/assets retain their
MIT grant in [LICENSE](LICENSE). Nibbler/Merida piece PNGs are included with
upstream notices and editable Merida SVGs. No Nibbler application code or Stockfish
binary is included. The source ZIP includes Nocturne source and the installed python-chess
Python source. Qt/Python and dependency details are in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
