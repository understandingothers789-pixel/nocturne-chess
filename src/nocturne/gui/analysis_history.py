"""Optional interactive node checkpoints and bounded, cancellable tactic scans."""
from copy import deepcopy
from collections import OrderedDict

import chess
from PySide6.QtCore import QTimer, Signal, Qt
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QGridLayout, QHBoxLayout, QScrollArea,
                              QPushButton, QComboBox, QLabel, QFrame, QSizePolicy)
from .candidates import CandidatePanel
from .moves import MoveText
from .widgets import ElidedLabel
from ..snapshots import node_label
from ..tactic_studies import material_studies
from ..tactics import tactic_patterns
from ..engine.uci_types import score_label


class _RankingSelector(QComboBox):
    def wheelEvent(self, event):
        # Let the surrounding analysis panel scroll without changing the ranking.
        event.ignore()


class AnalysisHistory(QWidget):
    focus_changed = Signal(bool)
    viewing = Signal(bool)
    preview = Signal(list, int, str)
    preview_end = Signal()
    insert = Signal(list)

    def __init__(self, busy, parent=None, *, position_scores=None):
        super().__init__(parent)
        self.busy = busy
        self.position_scores = position_scores or (lambda pv: {})
        self.records = OrderedDict()
        self.key = None
        self.session = None
        self.selected = None
        self.anchor = []
        self.root = None
        self.live = {}
        self.checkpoints = {}
        self.fresh_checkpoints = set()
        self.next_nodes = 1_000_000
        self.focused = False
        self.scanning = False
        self.min_ply, self.max_ply = 4, 12
        self.scan_token = 0
        self._tactic_details = []
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedHeight(40)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.tabs = QWidget()
        self.tabs_layout = QHBoxLayout(self.tabs)
        self.tabs_layout.setContentsMargins(0, 0, 0, 0)
        scroll.setWidget(self.tabs)
        layout.addWidget(scroll)
        self.controls = QGridLayout()
        self._compact_controls = None
        self.mode = _RankingSelector()
        self.mode.addItems(['Rank at that time', 'Keep moves in place'])
        self.mode.setToolTip('Show each checkpoint’s original ranking, or align matching moves across checkpoints.')
        self.mode.currentIndexChanged.connect(self._mode_changed)
        self.find = QPushButton('Find tactics')
        self.find.setToolTip('Stop analysis, then scan the displayed lines for checkmates and clear ways to win material. Set how far to look under More details.')
        self.find.clicked.connect(self.scan)
        self.reorder = QPushButton('Update move order')
        self.reorder.setAccessibleName('Update move order')
        self.reorder.setToolTip('Rebuild the fixed move order from the latest live rankings.')
        self.reorder.clicked.connect(self._mode_changed)
        self.reorder.hide()
        self.caption = ElidedLabel()
        self.caption.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        self.caption.setText('Viewing: Live')
        layout.addLayout(self.controls)
        self._arrange_controls(False)
        self.back = QPushButton('Back to analysis')
        self.back.setToolTip('Restore Stockfish and the panels below it. Tactic results remain available until the position or search changes.')
        self.back.clicked.connect(lambda: self.set_focus(False))
        self.back.hide()
        layout.addWidget(self.back)
        self.panel = CandidatePanel(MoveText(auto_fit=True), checkpoint=True)
        self.panel.show_line_depth = True
        self.panel.preview.connect(self._preview)
        self.panel.preview_end.connect(self.preview_end)
        self.panel.navigate.connect(self._insert)
        self.panel.hide()
        layout.addWidget(self.panel)
        self.result_scroll = QScrollArea()
        self.result_scroll.setWidgetResizable(True)
        self.result_scroll.setMaximumHeight(300)
        self.result_scroll.hide()
        result_body = QWidget()
        self.results = QVBoxLayout(result_body)
        self.results.setContentsMargins(0, 0, 0, 0)
        self.result_scroll.setWidget(result_body)
        layout.addWidget(self.result_scroll, 1)
        self.results.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.poll = QTimer(self)
        self.poll.setInterval(250)
        self.poll.timeout.connect(self._availability)
        self._buttons()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._arrange_controls(event.size().width() < 490)

    def _arrange_controls(self, compact):
        if compact == self._compact_controls:
            return
        self._compact_controls = compact
        self.reorder.setText("Reorder" if compact else "Update move order")
        grid = self.controls
        while grid.count():
            grid.takeAt(0)
        grid.addWidget(self.mode, 0, 0)
        grid.addWidget(self.find, 0, 1)
        if compact:
            grid.addWidget(self.caption, 1, 0)
            grid.addWidget(self.reorder, 1, 1)
        else:
            grid.addWidget(self.reorder, 0, 2)
            grid.addWidget(self.caption, 0, 3)

    def showEvent(self, event):
        super().showEvent(event)
        self._availability()
        self.poll.start()

    def hideEvent(self, event):
        self.poll.stop()
        self.cancel()
        super().hideEvent(event)

    def position(self, key, fen, turn):
        if self.key == key:
            return
        self.cancel()
        self.key = key
        self.root, self.turn = fen, turn
        self.session = None
        self.fresh_checkpoints.clear()
        self.live = {}
        self.checkpoints = self.records.setdefault(key, {})
        self.records.move_to_end(key)
        while len(self.records) > 128:
            self.records.popitem(last=False)
        self.next_nodes = max(self.checkpoints, default=500_000) * 2
        self.anchor = []
        self.select(None)

    def observe(self, session, lines, nodes, *, display=True):
        new_session = self.session != session
        if new_session:
            self.session = session
            self.fresh_checkpoints.clear()
            self.next_nodes = 1_000_000
            self.cancel()
            if display:
                self._buttons()
        self.live = deepcopy(lines)
        if display and new_session and self.selected is not None:
            self._render()
        if self.mode.currentIndex() and not self.anchor:
            self.anchor = [x['pv'][0] for _, x in sorted(lines.items()) if x.get('pv')]
        crossed = None
        while nodes >= self.next_nodes:
            crossed = self.next_nodes
            self.next_nodes *= 2
        if crossed is not None:
            # A single output must never masquerade as multiple checkpoints.
            # live is replaced, not mutated, by subsequent output. Share this
            # detached copy with the checkpoint instead of copying every PV twice.
            self.checkpoints[crossed] = (nodes, self.live)
            self.fresh_checkpoints.add(crossed)
            if display:
                self._buttons()
            if display and self.selected == crossed:
                self._render()
        if display and self.selected is None and self.mode.currentIndex():
            self._render()

    def _clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def _buttons(self):
        self._clear_layout(self.tabs_layout)
        for value in [None] + sorted(self.checkpoints):
            button = QPushButton('Live' if value is None else node_label(value))
            button.setCheckable(True)
            button.setChecked(self.selected == value)
            if value is None:
                button.setToolTip('Return to the latest search output for this position.')
            else:
                actual, lines = self.checkpoints[value]
                previous = value not in self.fresh_checkpoints
                origin = 'Previous run' if previous else 'Current run'
                button.setToolTip(f'{origin}: first captured output at {actual:,} nodes. {len(lines)} MultiPV lines; individual lines may have different depths.')
                button.setProperty('previousRun', previous)
                if previous:
                    button.setText(node_label(value) + ' •')
                    button.setAccessibleName(node_label(value) + ', previous run')
            button.clicked.connect(lambda checked=False, v=value: self.select(v))
            self.tabs_layout.addWidget(button)
        self.tabs_layout.addStretch()

    def select(self, value):
        self.cancel()
        self.selected = value
        self.preview_end.emit()
        self._buttons()
        self._render()

    def _mode_changed(self):
        self.anchor = [x['pv'][0] for _, x in sorted(self.live.items()) if x.get('pv')]
        self.reorder.setVisible(bool(self.mode.currentIndex()))
        self.select(self.selected)

    def shown(self):
        return self.live if self.selected is None else self.checkpoints[self.selected][1]

    def _render(self):
        historical = self.selected is not None or bool(self.mode.currentIndex())
        self.viewing.emit(historical and not self.isHidden())
        self.panel.setVisible(historical and not self.focused)
        previous = self.selected is not None and self.selected not in self.fresh_checkpoints
        self.caption.setText('Viewing: ' + ('Live' if self.selected is None else node_label(self.selected))
                             + (' · previous run' if previous else ''))
        if not historical:
            return
        self.panel.clear()
        lines = self.shown()
        self.panel.set_multipv(max(1, len(lines), len(self.anchor)))
        self.panel.reserve_slots(max(1, len(lines), len(self.anchor)))
        if self.mode.currentIndex():
            by_move = {x['pv'][0]: x for x in lines.values() if x.get('pv')}
            for rank, move in enumerate(self.anchor, 1):
                info = by_move.get(move)
                if info:
                    self.panel.update_line(dict(info, multipv=rank), self.turn, light=self.panel.light)
                    header = self.panel.rows[rank][1]
                    header.setText(f'Rank at checkpoint: #{info["multipv"]}')
                    header.show()
                else:
                    name = chess.Board(self.root).san(chess.Move.from_uci(move))
                    self.panel.rows[rank][2].setText(f'{name} — Not in captured MultiPV')
        else:
            for info in lines.values():
                self.panel.update_line(info, self.turn, light=self.panel.light)

    def _preview(self, rank, ply):
        info = self.panel.lines.get(rank)
        if info:
            self.preview.emit(info['pv'], ply, 'Analysis checkpoint')

    def _insert(self, rank, ply):
        info = self.panel.lines.get(rank)
        if info:
            self.insert.emit(info['pv'][:ply])

    def _availability(self):
        if self.busy() and self.scanning:
            self.cancel()
        self.find.setEnabled(self.scanning or (not self.busy() and bool(self.live or self.checkpoints)))

    def set_focus(self, focused):
        self.focused = focused
        self.back.setVisible(focused)
        self.result_scroll.setMaximumHeight(16777215 if focused else 300)
        self.panel.setVisible(not focused and (self.selected is not None or bool(self.mode.currentIndex())))
        self.focus_changed.emit(focused)
        if not focused:
            self.preview_end.emit()

    def show_idea(self, pv, ply, text):
        self.set_focus(True)
        self.preview.emit(pv, ply, text)

    def _select_tactic(self, detail, entry, checked):
        for button, widget in self._tactic_details:
            widget.setVisible(checked and widget is detail)
            button.setChecked(checked and widget is detail)
        if checked:
            self.show_idea(entry['pv'], entry['ply'], entry['text'])
        else:
            self.preview_end.emit()

    def cancel(self):
        self.set_focus(False)
        self.scan_token += 1
        self.scanning = False
        self.find.setText('Find tactics')
        self._clear_layout(self.results)
        self._tactic_details.clear()
        self.result_scroll.hide()

    def scan(self):
        if self.scanning:
            self.cancel()
            return
        if self.busy() or not self.root:
            return
        self.cancel()
        self.scanning = True
        self.find.setText('Cancel')
        token = self.scan_token
        tasks = iter(sorted(deepcopy(self.shown()).items()))
        findings = {}
        line_count = 0
        truncated = 0
        self.result_scroll.show()
        self.set_focus(True)
        move_range = f'Half-moves {self.min_ply}–{self.max_ply}'
        note = QLabel(f'{move_range} · Checking the displayed lines…')
        note.setWordWrap(True)
        note.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        self.results.addWidget(note)

        def render():
            self.scanning = False
            self.find.setText('Find tactics')
            entries = sorted(findings.values(), key=lambda entry: (
                2 if entry['study'] else 0 if entry['title'] == 'Checkmate' else 1,
                not entry['verified_eval'], entry['ply']))
            tactics_count = sum(not entry['study'] for entry in entries)
            studies_count = len(entries) - tactics_count
            counts = f'{tactics_count} clear tactic' + ('s' if tactics_count != 1 else '')
            if studies_count:
                counts += f' · {studies_count} material ' + ('study' if studies_count == 1 else 'studies')
            lines_label = 'line' if line_count == 1 else 'lines'
            note.setText(f'{counts} in {line_count} {lines_label} · {move_range}. '
                         + ('Select a row to explore.' if entries else 'You can include earlier moves under More details.')
                         + (f' {truncated} lines truncated.' if truncated else ''))
            note.setToolTip('A half-move is one move by either player. A material study compares the pieces each side has and the engine’s evaluation.')
            for entry in entries[:24]:
                frame = QFrame()
                frame.setObjectName('panel')
                frame.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
                card = QVBoxLayout(frame)
                card.setSpacing(6)
                card.setContentsMargins(6, 3, 6, 3)
                where = entry['move'] if entry['ply'] else "Current position"
                ranks = ', '.join(str(r) for r in entry['ranks'])
                prefix = 'Material study · ' if entry['study'] else ''
                row_button = QPushButton(f"{prefix}{entry['title']} · {where} · lines {ranks}")
                row_button.setCheckable(True)
                row_button.setStyleSheet('text-align:left;')
                row_button.setToolTip(entry['text'])
                card.addWidget(row_button)
                detail = QWidget()
                detail_layout = QVBoxLayout(detail)
                detail_layout.setContentsMargins(0, 4, 0, 4)
                description = QLabel(entry['text'])
                description.setWordWrap(True)
                description.setTextFormat(Qt.TextFormat.PlainText)
                detail_layout.addWidget(description)
                source = QLabel(f"Line {entry['source_rank']} · starts with {entry['root_move']} · "
                                f"depth {entry['depth']} · starting evaluation for White {entry['evaluation']}")
                source.setWordWrap(True)
                detail_layout.addWidget(source)
                board = chess.Board(self.root)
                items = []
                for ply, uci in enumerate(entry['pv'], 1):
                    move = board.parse_uci(uci)
                    items.append((board.san(move), ply))
                    board.push(move)
                moves = MoveText(auto_fit=True, compact=True)
                moves.set_moves(items, figurines=True)
                moves.move_hovered.connect(lambda n, p=entry['pv'], t=entry['text']: self.preview.emit(p, n, t))
                moves.move_clicked.connect(lambda n, p=entry['pv'], t=entry['text']: self.show_idea(p, n, t))
                moves.preview_ended.connect(self.preview_end)
                detail_layout.addWidget(moves)
                actions = QHBoxLayout()
                for title, ply in (('Before move', entry['setup']),
                                   ('Show position', entry['ply'])):
                    button = QPushButton(title)
                    button.setToolTip('Focus the tactics panel and preview this position. Hover over the continuation to explore each move.')
                    button.clicked.connect(lambda checked=False, p=entry['pv'], n=ply, t=entry['text']:
                                           self.show_idea(p, n, t))
                    actions.addWidget(button)
                insert = QPushButton('Add line')
                insert.setToolTip('Add the captured continuation as a variation in the current game.')
                insert.clicked.connect(lambda checked=False, p=entry['pv']: self.insert.emit(p))
                actions.addWidget(insert)
                detail_layout.addLayout(actions)
                card.addWidget(detail)
                detail.hide()
                self._tactic_details.append((row_button, detail))
                row_button.clicked.connect(lambda checked, d=detail, e=entry: self._select_tactic(d, e, checked))
                self.results.addWidget(frame)
            if len(entries) > 24:
                self.results.addWidget(QLabel(f'Showing the first 24 of {len(entries)} ideas. Narrow the ply range to focus the scan.'))

        def step():
            nonlocal line_count, truncated
            if token != self.scan_token or self.busy():
                if token == self.scan_token:
                    self.cancel()
                return
            task = next(tasks, None)
            if task is None:
                render()
                return
            rank, info = task
            line_count += 1
            board = chess.Board(self.root)
            pv = []
            for text in info.get('pv', []):
                try:
                    move = board.parse_uci(text)
                    if not move:
                        raise ValueError("Null move in PV")
                    board.push(move)
                except ValueError:
                    truncated += 1
                    break
                pv.append(text)
            if not pv:
                QTimer.singleShot(0, self, step)
                return
            root = chess.Board(self.root)
            cp = info.get('score_value')
            white_score = (cp if root.turn else -cp) if (
                info.get('score_type') == 'cp' and info.get('bound', 'exact') == 'exact' and type(cp) is int
            ) else None
            studies = list(material_studies(
                self.root, pv, white_score, self.position_scores(pv[:self.max_ply]),
                first_ply=self.min_ply, last_ply=self.max_ply,
            ))

            def add(key, ply, setup, title, text, *, study=False, verified_eval=False):
                previous = findings.get(key)
                if previous:
                    if rank not in previous['ranks']:
                        previous['ranks'].append(rank)
                    if not verified_eval or previous['verified_eval']:
                        return
                ranks = previous['ranks'] if previous else [rank]
                at_idea = root.copy(stack=False)
                for uci in pv[:max(0, ply - 1)]:
                    at_idea.push_uci(uci)
                findings[key] = dict(
                    pv=pv, ply=ply, setup=setup, title=title, text=text,
                    move=(f"{at_idea.fullmove_number}{'. ' if at_idea.turn else '… '}"
                          f"{at_idea.san(chess.Move.from_uci(pv[ply - 1]))}") if ply else '',
                    ranks=ranks, source_rank=rank, depth=info.get('depth', '—'),
                    study=study, verified_eval=verified_eval,
                    root_move=root.san(chess.Move.from_uci(pv[0])),
                    evaluation=score_label(info, self.turn) if 'score_type' in info else '—',
                )

            for idea in studies:
                add(('material', idea.signature), idea.ply, idea.setup, idea.title, idea.description,
                    study=True, verified_eval=idea.verified_eval)
            for idea in tactic_patterns(self.root, pv, self.max_ply, self.min_ply):
                text = ' '.join(part for part in (idea.explanation, idea.example) if part)
                add((idea.title, pv[idea.ply - 1], idea.explanation), idea.ply, idea.ply - 1, idea.title, text)
            QTimer.singleShot(0, self, step)
        QTimer.singleShot(0, self, step)
