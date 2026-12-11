import os
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import unittest
import tempfile
from pathlib import Path
import chess
from PySide6.QtWidgets import QApplication
from nocturne.gui.analysis_history import AnalysisHistory
from nocturne.tactics import tactic_patterns
from nocturne.tactic_studies import material_studies


def line(move, rank=1, nodes=1_000_000):
    b = chess.Board()
    san = b.san(chess.Move.from_uci(move))
    return dict(pv=[move], san=[san], multipv=rank, nodes=nodes, depth=12,
                score=30, score_type='cp', score_value=30)


class CheckpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.busy = False
        self.widget = AnalysisHistory(lambda: self.busy)
        self.widget.position('a', chess.STARTING_FEN, 1)

    def tearDown(self):
        self.widget.close()
        self.widget.deleteLater()
        self.app.processEvents()

    def test_doubling_frozen_snapshot_order_missing_and_new_search(self):
        w = self.widget
        w.observe(1, {1: line('e2e4'), 2: line('d2d4', 2)}, 1_000_000)
        w.observe(1, {1: line('d2d4'), 2: line('e2e4', 2)}, 4_100_000)
        self.assertEqual(list(w.checkpoints), [1_000_000, 4_000_000])
        w.mode.setCurrentIndex(1)
        w.select(1_000_000)
        self.assertEqual(w.panel.lines[1]['pv'], ['d2d4'])
        w.observe(1, {1: line('c2c4')}, 8_000_000)
        self.assertEqual(w.panel.lines[1]['pv'], ['d2d4'])
        w.select(8_000_000)
        self.assertFalse(w.panel.lines)
        w.observe(2, {1: line('e2e4')}, 1_000_000)
        self.assertEqual(sorted(w.checkpoints), [1_000_000, 4_000_000, 8_000_000])
        self.assertEqual(w.fresh_checkpoints, {1_000_000})
        w.select(8_000_000)
        self.assertIn('previous run', w.caption.text())
        self.assertEqual(w.selected, 8_000_000)

    def test_navigation_restores_position_and_scan_cancels_on_search(self):
        w = self.widget
        w.observe(1, {1: line('e2e4')}, 1_000_000)
        w.position('b', chess.STARTING_FEN, 1)
        self.assertFalse(w.checkpoints)
        w.position('a', chess.STARTING_FEN, 1)
        w.select(1_000_000)
        w.scan()
        self.assertTrue(w.scanning)
        self.busy = True
        w._availability()
        self.assertFalse(w.scanning)
        w.scan()
        self.assertFalse(w.scanning)

    def test_window_collects_complete_multipv_and_keeps_snapshot_frozen(self):
        from nocturne.gui.window import MainWindow
        with tempfile.TemporaryDirectory() as folder:
            window = MainWindow(Path(folder))
            try:
                window.analysis_history_toggle.setChecked(True)
                job = dict(turn=1, multipv=2, generation=123, identity=window._position_identity())
                window._job = job
                window.engine.generation = 123
                window.engine._validated_info = lambda info: info.copy()
                window.engine.connection.observation.emit(123, line('e2e4', 1))
                self.assertFalse(window.checkpoint_history.checkpoints)
                window.engine.connection.observation.emit(123, line('d2d4', 2))
                self.assertEqual(len(window.checkpoint_history.checkpoints), 1)
                window.checkpoint_history.select(1_000_000)
                window.engine.connection.observation.emit(123, line('c2c4', 1, 4_000_000))
                self.assertEqual(window.checkpoint_history.panel.lines[1]['pv'], ['e2e4'])
                captured = window.checkpoint_history.checkpoints[4_000_000][1]
                self.assertTrue(captured[3]['historical'])
                self.assertEqual(captured[3]['pv'], ['e2e4'])
                self.assertTrue(window.candidates.isHidden())
                window.analysis_history_toggle.setChecked(False)
                self.assertFalse(window.candidates.isHidden())
            finally:
                window.close()
                window.deleteLater()
                self.app.processEvents()

    def test_window_updates_maia_badges_for_selected_checkpoint(self):
        from nocturne.gui.window import MainWindow
        with tempfile.TemporaryDirectory() as folder:
            window = MainWindow(Path(folder))
            try:
                window.analysis_mode = True
                window.config.update(maia_enabled=True, maia_rating=2200)
                window.analysis_history_toggle.setChecked(True)
                history = window.checkpoint_history
                history.observe(1, {1: line('e2e4'), 2: line('d2d4', 2)}, 4_000_000)
                history.observe(1, {1: line('d2d4'), 2: line('e2e4', 2)}, 8_000_000)
                policies = {'2200': {'e2e4': .75, 'd2d4': .25},
                            '2600': {'e2e4': .62, 'd2d4': .38}}
                window.maia.changed.emit(policies)
                history.select(4_000_000)
                labels = history.panel.maia_labels
                self.assertEqual([labels[i].text() for i in (1, 2)], ['75.0%', '25.0%'])
                self.assertFalse(labels[1].isHidden())
                history.mode.setCurrentIndex(1)
                labels = history.panel.maia_labels
                self.assertEqual(labels[1].text(), '25.0%')
                window.config['maia_rating'] = 2600
                window.maia.changed.emit(policies)
                self.assertEqual(labels[1].text(), '38.0%')
                window.config['maia_enabled'] = False
                window.maia.changed.emit(policies)
                self.assertTrue(labels[1].isHidden())
            finally:
                window.close()
                window.deleteLater()
                self.app.processEvents()

    def test_history_controls_do_not_overlap_maia_heading(self):
        from nocturne.gui.window import MainWindow
        with tempfile.TemporaryDirectory() as folder:
            window = MainWindow(Path(folder))
            try:
                window.resize(1000, 700)
                window.analysis_mode = True
                window.config.update(maia_enabled=True, maia_rating=2200)
                window._refresh()
                window.show()
                self.app.processEvents()
                heading = window.maia_column_title
                toggle = window.analysis_history_toggle
                heading_rect = heading.rect().translated(heading.mapTo(window, heading.rect().topLeft()))
                toggle_rect = toggle.rect().translated(toggle.mapTo(window, toggle.rect().topLeft()))
                self.assertFalse(heading_rect.intersects(toggle_rect))
                self.assertGreaterEqual(heading_rect.left() - toggle_rect.right(), 12)
                self.assertLess(abs(heading_rect.center().y() - toggle_rect.center().y()), 10)
            finally:
                window.close()
                window.deleteLater()
                self.app.processEvents()

    def test_capture_preserves_depth_and_grey_candidate(self):
        w = self.widget
        grey = dict(line('d2d4', 2), historical=True, depth=9)
        w.observe(1, {1: line('e2e4'), 2: grey}, 1_000_000)
        w.select(1_000_000)
        self.assertEqual(w.panel.rows[1][2].candidate_depth, 12)
        self.assertEqual(w.panel.rows[2][2].candidate_depth, 9)
        self.assertTrue(w.panel.rows[2][2].candidate_historical)
        grey['depth'] = 30
        self.assertEqual(w.panel.lines[2]['depth'], 9)
        previews = []
        w.preview.connect(lambda pv, ply, name: previews.append(pv))
        w._preview(2, 1)
        self.assertEqual(previews, [['d2d4']])

    def test_history_and_archive_observers_can_be_toggled_independently(self):
        from nocturne.gui.engine import EngineController
        engine = EngineController()
        try:
            engine.set_history_capture(True)
            engine.set_snapshot_capture(True)
            engine.set_snapshot_capture(False)
            self.assertTrue(engine.connection.observe_nodes)
            engine.set_history_capture(False)
            self.assertFalse(engine.connection.observe_nodes)
            engine.set_snapshot_capture(True)
            engine.set_history_capture(True)
            engine.set_history_capture(False)
            self.assertTrue(engine.connection.observe_nodes)
        finally:
            engine.connection.close()

    def test_hidden_history_does_not_poll(self):
        w = self.widget
        self.assertFalse(w.poll.isActive())
        w.show()
        self.app.processEvents()
        self.assertTrue(w.poll.isActive())
        w.hide()
        self.assertFalse(w.poll.isActive())

    def test_fork_and_mate_require_a_concrete_result(self):
        fen = 'r3k3/7p/8/1N6/8/8/8/R3K3 w - - 0 1'
        idea, = tactic_patterns(fen, ['b5c7'], min_ply=1)
        self.assertEqual((idea.ply, idea.title), (1, 'Fork'))
        self.assertIn('knight on c7 attacks the king and rook on a8', idea.explanation)
        self.assertIn('Nxa8', idea.example)
        self.assertFalse(tactic_patterns(fen, ['b5c7']))
        # Ne4 attacks both pieces, but the queen can simply take the knight.
        self.assertFalse(tactic_patterns('4k3/8/3r1q2/8/8/2N5/8/4K3 w - - 0 1', ['c3e4'], min_ply=1))
        self.assertFalse(tactic_patterns(chess.STARTING_FEN, ['e2e4', 'e7e5'], min_ply=1))
        idea, = tactic_patterns(chess.STARTING_FEN, ['f2f3', 'e7e5', 'g2g4', 'd8h4'])
        self.assertEqual((idea.ply, idea.title), (4, 'Checkmate'))
        self.assertIn('no legal escape', idea.explanation)

    def test_discovery_filters_attacks_with_an_easy_escape(self):
        quiet = '6k1/8/6p1/7b/8/5N2/8/3Q2K1 w - - 0 1'
        self.assertFalse(tactic_patterns(quiet, ['f3e1'], min_ply=1))
        escapable = '7k/8/8/8/4q3/8/2N5/1B4K1 w - - 0 1'
        self.assertFalse(tactic_patterns(escapable, ['c2a3'], min_ply=1))
        tactical = '4k3/8/8/8/4N3/5P1r/8/K3R3 w - - 0 1'
        idea, = tactic_patterns(tactical, ['e4g5'], min_ply=1)
        self.assertEqual(idea.title, 'Discovered check')
        self.assertIn('rook on e1 now gives check', idea.explanation)
        self.assertIn('rook on h3', idea.explanation)

    def test_pin_needs_a_capture_that_stays_profitable(self):
        fen = '4k3/8/8/8/4n3/8/8/R6K w - - 0 1'
        idea, = tactic_patterns(fen, ['a1e1'], min_ply=1)
        self.assertEqual(idea.title, 'Pin')
        self.assertIn('pins the knight on e4 to its king', idea.explanation)
        safe_knight = '4k3/8/4n3/8/8/8/8/R6K w - - 0 1'
        self.assertFalse(tactic_patterns(safe_knight, ['a1e1'], min_ply=1))

    def test_compact_rows_merge_reordered_prefixes_and_expand_on_selection(self):
        from PySide6.QtTest import QTest
        from PySide6.QtWidgets import QPushButton
        w = self.widget
        w.position('fork', 'r3k3/7p/8/1N6/8/8/8/R3K3 w - - 0 1', 1)
        w.min_ply = 1
        w.live = {1: dict(pv=['b5c7'], multipv=1),
                  2: dict(pv=['a1a2', 'h7h6', 'b5c7'], multipv=2)}
        w.scan()
        QTest.qWait(50)
        self.assertEqual(len(w._tactic_details), 1)
        button, detail = w._tactic_details[0]
        self.assertIn('Fork · 1. Nc7+', button.text())
        self.assertIn('lines 1, 2', button.text())
        self.assertTrue(detail.isHidden())
        button.click()
        self.assertFalse(detail.isHidden())
        button.click()
        self.assertTrue(detail.isHidden())
        self.assertTrue(w.results.itemAt(1).widget().findChildren(QPushButton))

    def test_tactic_continuations_have_compact_spacing_and_contiguous_hover(self):
        from PySide6.QtTest import QTest
        from nocturne.gui.moves import MoveText
        w = self.widget
        w.position('fork', 'r3k3/7p/8/1N6/8/8/8/4K3 w - - 0 1', 1)
        w.min_ply = 1
        w.live = {1: dict(pv=['b5c7', 'e8f7'], multipv=1)}
        w.scan()
        QTest.qWait(50)
        moves = w.results.itemAt(1).widget().findChild(MoveText)
        self.assertEqual(moves.toPlainText(), 'Nc7+ Kf7')
        self.assertTrue(moves.continuous_preview)
        self.assertEqual(moves.document().begin().blockFormat().lineHeight(), 100)
        previews = []
        w.preview.connect(lambda pv, ply, text: previews.append(ply))
        moves.move_hovered.emit(2)
        self.assertEqual(previews, [2])

    def test_teaching_positions_include_three_pawns_for_a_piece_at_root(self):
        from PySide6.QtTest import QTest

        fen = "7k/ppp5/8/8/8/8/8/K1B5 w - - 0 1"
        pv = ["c1d2", "h8g8"]
        widget = self.widget
        widget.position("imbalanced", fen, 1)
        widget.live = {1: dict(pv=pv, multipv=1, depth=18, score_type="cp", score_value=20)}
        previews = []
        widget.preview.connect(lambda _pv, ply, _name: previews.append(ply))
        widget.scan()
        QTest.qWait(50)
        button, _ = widget._tactic_details[0]
        self.assertIn("minor piece for 3 pawns · Current position", button.text())
        button.click()
        self.assertEqual(previews, [0])

    def test_compensated_deficit_prefers_cached_score_and_requires_stable_material(self):
        fen = "2r4k/8/7n/8/8/3B4/8/R6K w - - 0 1"
        pv = ["d3c4", "c8c4", "h1g1", "h8g8"]
        options = dict(first_ply=1, last_ply=12)
        self.assertFalse(list(material_studies(fen, pv, 0, {2: -100}, **options)))
        self.assertFalse(list(material_studies(fen, pv, None, {}, **options)))
        self.assertFalse(list(material_studies(fen, pv[:2], 0, {}, **options)))
        study, = material_studies(fen, pv, -250, {2: -99}, **options)
        self.assertEqual((study.title, study.ply, study.setup), ("White down 3 points", 2, 1))
        self.assertTrue(study.verified_eval)
        self.assertIn("Stockfish gives White -0.99 in this position", study.description)
        self.assertFalse(list(material_studies(fen, pv, 0, {}, **options)))

        fen = "7k/8/8/8/8/8/PP6/K7 b - - 0 1"
        self.assertFalse(list(material_studies(fen, ["h8g8", "a1b1"], 100, {}, **options)))
        study, = material_studies(fen, ["h8g8", "a1b1"], -120, {}, **options)
        self.assertEqual(study.title, "Black down 2 points")
        self.assertIn("Stockfish gives Black +1.20", study.description)

    def test_delayed_recapture_is_not_a_sacrifice(self):
        fen = 'rnbqkbnr/ppp1pppp/8/3p4/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 2'
        pv = ['e2e4', 'd5e4', 'b1c3', 'g8f6', 'c3e4']
        self.assertFalse(tactic_patterns(fen, pv, min_ply=1))

    def test_tactic_scan_merges_shared_lines_and_exposes_preview_actions(self):
        from PySide6.QtTest import QTest
        from PySide6.QtWidgets import QPushButton
        widget = self.widget
        widget.position('fork', 'r3k3/7p/8/1N6/8/8/8/4K3 w - - 0 1', 1)
        widget.min_ply = 1
        widget.live = {rank: dict(pv=['b5c7'], multipv=rank, depth=12) for rank in (1, 2)}
        previews, inserted = [], []
        widget.preview.connect(lambda pv, ply, text: previews.append((pv, ply)))
        widget.insert.connect(inserted.append)
        widget.scan()
        QTest.qWait(50)
        self.assertFalse(widget.scanning)
        self.assertIn('1 clear tactic in 2 lines', widget.results.itemAt(0).widget().text())
        card = widget.results.itemAt(1).widget()
        buttons = {button.text(): button for button in card.findChildren(QPushButton)}
        buttons['Before move'].click()
        buttons['Show position'].click()
        buttons['Add line'].click()
        self.assertEqual([ply for _, ply in previews], [0, 1])
        self.assertEqual(inserted, [['b5c7']])
        widget.cancel()
        self.assertTrue(widget.result_scroll.isHidden())

    def test_tactics_focus_restores_engine_panels_and_full_continuation(self):
        from nocturne.gui.window import MainWindow
        from nocturne.gui.moves import MoveText
        from PySide6.QtTest import QTest
        with tempfile.TemporaryDirectory() as folder:
            window = MainWindow(Path(folder))
            try:
                history = window.checkpoint_history
                history.position('fork', 'r3k3/7p/8/1N6/8/8/8/4K3 w - - 0 1', 1)
                history.min_ply = 1
                history.live = {1: dict(pv=['b5c7', 'e8f7'], multipv=1, depth=12)}
                history.scan()
                for _ in range(100):
                    if not history.scanning:
                        break
                    QTest.qWait(10)
                self.assertFalse(history.scanning, 'tactics scan did not finish')
                self.assertTrue(history.focused)
                self.assertTrue(window.candidate_splitter.isHidden())
                card = history.results.itemAt(1).widget()
                self.assertIn('Kf7', card.findChild(MoveText).toPlainText())
                history.back.click()
                self.assertFalse(window.candidate_splitter.isHidden())
                self.assertFalse(history.result_scroll.isHidden())
                history.show_idea(['b5c7'], 1, 'Fork')
                self.assertTrue(window.candidate_splitter.isHidden())
                history.cancel()
                self.assertFalse(window.candidate_splitter.isHidden())
            finally:
                window.close()
                window.deleteLater()
                self.app.processEvents()

    def test_background_capture_survives_hidden_toggle_and_restores_milestones(self):
        from nocturne.gui.window import MainWindow
        with tempfile.TemporaryDirectory() as folder:
            window = MainWindow(Path(folder))
            try:
                window.config['checkpoint_background'] = True
                window.engine.set_history_capture(window._capture_history_enabled())
                window.engine.generation = 321
                window._job = dict(turn=1, multipv=1, generation=321, identity=window._position_identity())
                window.engine._validated_info = lambda info: info.copy()
                window.engine.connection.observation.emit(321, line('e2e4', nodes=1_000_000))
                window.engine.connection.observation.emit(321, line('e2e4', nodes=64_000_000))
                history = window.checkpoint_history
                self.assertTrue(history.isHidden())
                self.assertFalse(window.candidates.isHidden())
                self.assertIn(64_000_000, history.checkpoints)
                window.analysis_history_toggle.setChecked(True)
                history.select(64_000_000)
                self.assertEqual(history.panel.lines[1]['pv'], ['e2e4'])
                window.analysis_history_toggle.setChecked(False)
                self.assertTrue(window.engine.history_capture)
                self.assertFalse(window.candidates.isHidden())
            finally:
                window.close()
                window.deleteLater()
                self.app.processEvents()
