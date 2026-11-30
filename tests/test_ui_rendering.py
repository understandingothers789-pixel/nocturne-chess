"""Small rendering checks, also runnable with QT_SCALE_FACTOR=1.25 or 2."""

import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PySide6.QtCore import QCoreApplication, QEvent, QPoint, QPointF, Qt, QUrl
from PySide6.QtGui import QFontMetrics, QMouseEvent, QWheelEvent
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QScrollArea

from nocturne.gui.board import BoardWidget, candidate_loss_color
from nocturne.gui.candidates import CandidatePanel
from nocturne.gui.moves import MoveText
from nocturne.gui.study_tabs import StudyTabBar
from nocturne.gui.theme import stylesheet
from nocturne.gui.widgets import EvaluationBar


class RenderingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_candidate_arrow_colors_follow_adjustable_loss_thresholds(self):
        green = candidate_loss_color(20, 20, 50)
        yellow = candidate_loss_color(21, 20, 50)
        red = candidate_loss_color(51, 20, 50)
        self.assertNotEqual(green, yellow)
        self.assertNotEqual(yellow, red)
        self.assertEqual(green.alpha(), 158)
        self.assertEqual(candidate_loss_color(40, 35, 45), yellow)

    def test_evaluation_bar_marks_the_midpoint_and_flips_with_the_board(self):
        bar = EvaluationBar()
        self.addCleanup(bar.close)
        bar.resize(25, 240)
        bar.set_score(300)
        bar._slide.setCurrentTime(bar._slide.duration())
        self.assertGreater(bar._fraction, 0.5)
        for flipped in (False, True):
            bar.flipped = flipped
            image = bar.grab().toImage()
            scale = image.devicePixelRatio()
            self.assertEqual(image.pixelColor(round(12 * scale), round(120 * scale)).name(), "#479ed0")
            self.assertEqual(image.pixelColor(round(12 * scale), round((20 if flipped else 220) * scale)).name(),
                             "#c0c0c0")

    def setUp(self):
        self._existing_windows = set(self.app.topLevelWidgets())
        # Run last, after each test's close callbacks. Let Qt delete parents and
        # children together rather than leaving Python's cyclic GC to choose
        # an arbitrary destruction order for connected widget wrappers.
        self.addCleanup(self._delete_test_windows)

    def _delete_test_windows(self):
        for widget in self.app.topLevelWidgets():
            if widget not in self._existing_windows:
                widget.close()
                widget.deleteLater()
        QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        self.app.processEvents()

    def test_tabs_keep_live_text_and_native_reordering_during_drag(self):
        class ObservedTabs(StudyTabBar):
            live_paints = 0

            def eventFilter(self, watched, event):
                handled = super().eventFilter(watched, event)
                if event.type() == QEvent.Type.Paint and handled:
                    self.live_paints += 1
                return handled

        bar = ObservedTabs()
        self.addCleanup(bar.close)
        bar.setStyleSheet(stylesheet(False))
        bar.setMovable(True)
        bar.setTabsClosable(True)
        bar.setExpanding(False)
        for title in ("Study — sharp text", "Recorded chess game", "Third PGN"):
            bar.addTab(title)
        bar.resize(700, 45)
        bar.show()
        self.app.processEvents()
        before = bar.grab().toImage()
        start = bar.tabRect(0).center()
        QTest.mousePress(bar, Qt.MouseButton.LeftButton, pos=start)
        self.app.processEvents()
        self.assertEqual(before, bar.grab().toImage())
        end = bar.tabRect(1).center()
        event = QMouseEvent(QEvent.Type.MouseMove, QPointF(end), QPointF(bar.mapToGlobal(end)),
                            Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier)
        QApplication.sendEvent(bar, event)
        self.app.processEvents()
        self.assertGreater(bar.live_paints, 0)
        self.assertEqual(bar.tabText(1), "Study — sharp text")
        QTest.mouseRelease(bar, Qt.MouseButton.LeftButton, pos=end)
        QTest.qWait(260)
        self.assertEqual(bar._drag_index, -1)
        self.assertEqual(bar.tabText(1), "Study — sharp text")
        self.assertTrue(bar.isMovable())

    def test_rank_labels_are_on_right_in_both_orientations(self):
        board = BoardWidget()
        self.addCleanup(board.close)
        board.resize(650, 650)
        board.show()
        self.app.processEvents()
        for flipped in (False, True):
            board.flipped = flipped
            board.coordinates = False
            bare = board.grab().toImage()
            board.coordinates = True
            labelled = board.grab().toImage()
            rect, unit = board._geometry()
            ratio = board.devicePixelRatioF()
            y, height = int(rect.top() * ratio), int(unit * 7 * ratio)
            width = int(unit * 0.25 * ratio)
            left = int(rect.left() * ratio)
            right = int((rect.right() - unit * 0.25) * ratio)
            self.assertEqual(bare.copy(left, y, width, height), labelled.copy(left, y, width, height))
            self.assertNotEqual(bare.copy(right, y, width, height), labelled.copy(right, y, width, height))

    def test_blue_stockfish_arrow_tracks_engine_rank_and_maia_rods_match_curves(self):
        board = BoardWidget()
        self.addCleanup(board.close)
        board.resize(600, 600)
        moves = [board.board.parse_uci(uci) for uci in ("d2d4", "e2e4", "g1f3")]
        board.maia_recommendations = [(moves[0], .2, "best"), (moves[1], .7, "best"), (moves[2], .1, "best")]
        board.set_recommendations([(moves[0], 1, "+0.2"), (moves[1], 2, "+0.1")])
        board.show()
        self.app.processEvents()
        arrows = []

        def record_arrow(painter, src, dst, unit, *, top=False):
            # Never retain QPainter in mock call history beyond paintEvent.
            arrows.append((src, dst, top))

        with patch.object(board, "_stockfish_arrow", new=record_arrow):
            board.grab()
        self.assertEqual(len(arrows), 2)
        blue = [entry for entry in arrows if entry[2]]
        self.assertEqual(len(blue), 1)
        self.assertEqual(blue[0][:2], (moves[0].from_sq, moves[0].to_sq))
        from nocturne.gui.maia_colors import curve_colors
        for light in (False, True):
            board.light = light
            rods = board._maia_rod_entries()
            self.assertEqual([(move, rank) for move, rank, color in rods], [(moves[1], 1), (moves[0], 2)])
            self.assertEqual([color for move, rank, color in rods], list(curve_colors(light)[:2]))

    def test_board_arrow_presets_hide_other_sources_and_merge_pair_agreement(self):
        from nocturne.gui.window import MainWindow

        directory = self.enterContext(tempfile.TemporaryDirectory())
        window = MainWindow(Path(directory))
        self.addCleanup(window.close)
        board = window.board_view
        e4, d4, c4, nf3, nc3 = [
            board.legal_by_uci[uci] for uci in ("e2e4", "d2d4", "c2c4", "g1f3", "b1c3")
        ]
        board.resize(420, 420)
        board.set_recommendations([
            (e4, 1, "+0.40", 0, ("cp", 40, (160, 800, 40))),
            (d4, 2, "+0.35", 5, ("cp", 35, None)),
            (c4, 3, "−4.00", 440, ("cp", -400, None)),
        ])
        board.set_maia_recommendations([(nf3, 0.4, "best"), (c4, 0.35, "best"), (e4, 0.2, "best")])
        board.leela_recommendations = [(e4, 1), (nc3, 2)]
        board.branch_moves = [c4]
        clicks = []
        board.move_requested.disconnect(window._human_move)
        board.move_requested.connect(clicks.append)
        for key in ("lichess", "lichess-ranked", "lichess-evaluation", "nibbler"):
            window.board_arrow_actions[key].trigger()
            self.assertEqual(window.store.get("settings")["board_arrow_layout"], key)
            board.overlays = True
            with patch.object(board, "_draw_maia_rods", side_effect=AssertionError), \
                    patch.object(board, "_draw_paired_arrows", side_effect=AssertionError):
                with_arrows = board.grab().toImage()
            self.assertFalse(board._smart_request(nf3.to_sq, None))
            self.assertTrue(board._smart_request(e4.to_sq, None))
            self.assertEqual(clicks[-1], e4)
            board.overlays = False
            self.assertNotEqual(with_arrows, board.grab().toImage())
        self.assertEqual([(move, width) for move, width, _ in board._lichess_arrows()], [(e4, 15), (d4, 12)])
        self.assertEqual([(move, color.name(), label) for move, color, label in board._nibbler_arrows()],
                         [(e4, "#66aaaa", "+0.40"), (d4, "#66aa66", "+0.35")])
        window.board_arrow_actions["nibbler-multipv"].trigger()
        self.assertEqual([(move, color.name(), label) for move, color, label in board._nibbler_arrows()],
                         [(e4, "#66aaaa", "1"), (d4, "#66aa66", "2"), (c4, "#cc6666", "3")])

        window.board_arrow_actions["classic"].trigger()
        board.overlays = True
        with patch.object(board, "_draw_stockfish_badges", wraps=board._draw_stockfish_badges) as draw:
            board.grab()
        self.assertTrue(draw.call_args.kwargs["occupied"])
        self.assertEqual([board._stockfish_badge_label(move) for move, _, _ in draw.call_args.args[1]],
                         ["+0.40", "+0.35", "-4.00"])

        for key, expected, unique in (
            ("stockfish-leela", [("Stockfish", 1), ("Leela", 1)], {d4, nc3}),
            ("stockfish-maia", [("Stockfish", 1), ("Maia", 3)], {d4, nf3, c4}),
            ("leela-maia", [("Leela", 1), ("Maia", 3)], {nc3, nf3, c4}),
        ):
            window.board_arrow_actions[key].trigger()
            arrows = board._paired_arrows()
            self.assertEqual(set(arrows), unique | {e4})
            self.assertEqual(arrows[e4], expected)
            self.assertEqual(board._paired_badge_labels(e4, arrows[e4]),
                             [(source, "+0.40" if source == "Stockfish" else str(rank)) for source, rank in expected])
            self.assertEqual(sum(action.isChecked() for action in window.board_arrow_actions.values()), 1)
            self.assertEqual(window.store.get("settings")["board_arrow_layout"], key)
            self.assertTrue(all(name in window.board_arrow_key.text() for name, _ in expected))
            board.overlays = True
            with_arrows = board.grab().toImage()
            board.overlays = False
            self.assertNotEqual(with_arrows, board.grab().toImage())

    def test_nibbler_defaults_use_expected_score_loss_for_arrow_colors(self):
        board = BoardWidget()
        self.addCleanup(board.close)
        board.arrow_layout = "nibbler"
        moves = ("e2e4", "d2d4", "g1f3", "b1c3", "c2c4")
        board.set_recommendations([
            (board.legal_by_uci[uci], rank, "", None, ("cp", 0, (win, 0, 1000 - win)))
            for rank, (uci, win) in enumerate(zip(moves, (600, 590, 570, 550, 490)), 1)
        ])
        self.assertEqual([(move.uci(), color.name(), label) for move, color, label in board._nibbler_arrows()],
                         list(zip(moves, ("#66aaaa", "#66aa66", "#cccc66", "#cc6666"),
                                  ("+0.00", "+0.00", "+0.00", "+0.00"))))

    def test_nibbler_labels_use_white_centipawns_and_mate_distance(self):
        board = BoardWidget()
        self.addCleanup(board.close)
        board.arrow_layout = "nibbler"
        for turn in (1, -1):
            if turn == -1:
                position = board.board.copy()
                position.play_uci("e2e4")
                board.set_position(position)
            move = board.legal_by_uci["d2d4" if turn == 1 else "e7e5"]
            for kind, value, expected in (
                ("cp", 63, "+0.63"), ("cp", 263, "+2.63"), ("cp", -450, "-4.50"),
                ("cp", 999, "+9.99"), ("cp", -999, "-9.99"),
                ("cp", 1000, "9.99+"), ("cp", -1000, "-9.99-"),
                ("mate", 4, "M4"), ("mate", -4, "-M4"),
            ):
                board.set_recommendations([(move, 1, "", None, (kind, value * turn, None))])
                self.assertEqual(next(board._nibbler_arrows())[2], expected)
            board.set_recommendations([(move, 1, "", None, ("cp", -4 * turn, None))])
            self.assertEqual(board._stockfish_badge_label(move), "-0.04")

    def test_lichess_gray_arrows_match_reference_svg_widths_and_opacity(self):
        board = BoardWidget()
        self.addCleanup(board.close)
        board.arrow_layout = "lichess"
        board.resize(450, 450)
        moves = [board.legal_by_uci[uci] for uci in ("e2e4", "a2a3", "g2g3", "b1c3")]
        board.set_recommendations([
            (move, rank, "", -cp, ("cp", cp, None))
            for rank, (move, cp) in enumerate(zip(moves, (0, -10, -22, -22)), 1)
        ])
        self.assertEqual([(width / 64, color.alpha()) for _, width, color in board._lichess_arrows()],
                         [(0.234375, 102), (0.1875, 102), (0.171875, 102), (0.171875, 102)])
        with patch.object(board, "_render_lichess_layer", wraps=board._render_lichess_layer) as render:
            normal = board.grab().toImage()
            self.assertEqual(board.grab().toImage(), normal)
            render.assert_called_once()
            board.arrow_layout = "lichess-ranked"
            ranked = board.grab().toImage()
            self.assertNotEqual(ranked, normal)
            board.arrow_layout = "lichess-evaluation"
            evaluation = board.grab().toImage()
            self.assertNotEqual(evaluation, normal)
            self.assertNotEqual(evaluation, ranked)
            render.assert_called_once()
            board.flipped = True
            self.assertNotEqual(board.grab().toImage(), normal)
            self.assertEqual(render.call_count, 2)
            board.set_recommendations([(moves[0], 1, "")])
            board.grab()
            self.assertEqual(render.call_count, 3)

    def test_lichess_ranks_number_visible_moves_and_separate_shared_destinations(self):
        from nocturne.core.rules import Board

        board = BoardWidget()
        self.addCleanup(board.close)
        board.resize(330, 330)
        board.set_position(Board("4k3/8/8/8/8/8/8/1N2KN2 w - - 0 1"))
        board.set_recommendations([
            (board.legal_by_uci[uci], rank, "", -score, ("cp", score, None))
            for rank, (uci, score) in enumerate((("b1d2", 0), ("b1a3", -400), ("f1d2", -5)), 1)
        ])
        arrows = list(board._lichess_arrows())
        self.assertEqual([move.uci() for move, _, _ in arrows], ["b1d2", "f1d2"])
        rect, unit = board._geometry()
        font = board.font()
        font.setPixelSize(9)
        metrics = QFontMetrics(font)
        for flipped in (False, True):
            board.flipped = flipped
            placements = board._lichess_rank_positions(arrows, rect, unit, 13, metrics)
            self.assertEqual([rank for rank, _ in placements], [1, 2])
            self.assertFalse(placements[0][1].intersects(placements[1][1]))
            self.assertTrue(all(rect.contains(badge) for _, badge in placements))

        board.set_position(Board("1n2kbnr/r5pp/p2pb3/1pp1pP2/1Q6/2N1PP1P/PPP1PR2/R1B1KBN1 b k - 3 14"))
        moves = ("e6c4 e6f5 e8e7 g8h6 a7c7 e8f7 c5c4 e8d8 g8e7 h7h5 d6d5 h7h6 e8d7 e6f7 f8e7 e6b3 "
                 "e6d7 a7e7 e5e4 a7b7 a6a5 e6c8 a7f7 b8d7 c5b4 a7d7 g7g6 e6d5 e6a2 b8c6 a7a8 g8f6").split()
        board.set_recommendations([(board.legal_by_uci[uci], rank, "") for rank, uci in enumerate(moves, 1)])
        arrows = list(board._lichess_arrows())
        for flipped in (False, True):
            board.flipped = flipped
            placements = board._lichess_rank_positions(arrows, rect, unit, 13, metrics)
            self.assertEqual([rank for rank, _ in placements], list(range(1, 33)))
            self.assertFalse(any(badge.intersects(previous) for index, (_, badge) in enumerate(placements)
                                 for _, previous in placements[:index]))

    def test_vertical_candidate_transition_keeps_preview_until_real_exit(self):
        panel = CandidatePanel(MoveText(auto_fit=True))
        self.addCleanup(panel.close)
        for rank in (1, 2):
            panel.update_line(dict(multipv=rank, depth=18, score_type="cp", score_value=22,
                                   score=22, pv=["e2e4"], san=["e4"]), 1)
        endings = []
        panel.preview_end.connect(lambda: endings.append(True))
        panel._hover(1, 1)
        panel._defer_end_hover(1)
        panel._hover(2, 1)
        QTest.qWait(180)
        self.assertFalse(endings)
        self.assertEqual(panel.hovered, 2)
        panel._defer_end_hover(2)
        QTest.qWait(180)
        self.assertEqual(len(endings), 1)

    def test_first_move_follows_evaluation_on_same_visual_line(self):
        panel = CandidatePanel(MoveText(auto_fit=True))
        self.addCleanup(panel.close)
        panel.resize(800, 250)
        panel.update_line(dict(depth=18, seldepth=25, score_type="cp", score_value=22,
                               score=22, nodes=1000, pv=["e2e4", "e7e5"], san=["e4", "e5"]), 1)
        panel.show()
        self.app.processEvents()
        _, header, moves = panel.rows[1]
        self.assertTrue(" ".join(moves.toPlainText().split()).startswith("+0.22 e4 e5"))
        score = moves.document().find("+0.22")
        move = moves.document().find("e4")
        layout = move.block().layout()
        self.assertEqual(layout.lineForTextPosition(score.selectionStart()).y(),
                         layout.lineForTextPosition(move.selectionStart()).y())
        self.assertTrue(header.isHidden())
        gap = moves.document().find("e4")
        gap.setPosition(gap.selectionEnd())
        point = moves.cursorRect(gap).center() + QPoint(3, 0)
        self.assertEqual(moves._move_at(point).toString(), "move:1")
        end = moves.document().find("e5")
        end.setPosition(end.selectionEnd())
        self.assertTrue(moves._move_at(moves.cursorRect(end).center() + QPoint(12, 0)).isEmpty())

        panel.set_detailed(True)
        self.app.processEvents()
        self.assertGreater(header.mapTo(panel, QPoint()).y(), moves.mapTo(panel, QPoint()).y())
        panel.set_detailed(False)
        self.assertTrue(header.isHidden())

    def test_arrow_receives_real_pointer_click_and_expands_only_its_variation(self):
        panel = CandidatePanel(MoveText(auto_fit=True))
        area = QScrollArea()
        self.addCleanup(area.close)
        area.setWidgetResizable(True)
        area.setWidget(panel)
        available = self.app.primaryScreen().availableGeometry()
        area.resize(min(480, available.width() - 20), min(300, available.height() - 20))
        panel.set_multipv(2)
        info = dict(depth=18, seldepth=25, score_type="cp", score_value=22, score=22,
                    nodes=1000, pv=["g1f3", "g8f6", "f3g1", "f6g8"] * 12,
                    san=["Nf3", "Nf6", "Ng1", "Ng8"] * 12)
        for rank in (1, 2):
            panel.update_line(info | {"multipv": rank}, 1)
        area.show()
        self.app.processEvents()
        arrow = panel.expand_buttons[1]
        self.assertTrue(arrow.isVisible())
        for expected in (0, 1):
            center = arrow.mapToGlobal(arrow.rect().center())
            self.assertIs(QApplication.widgetAt(center), arrow)
            QTest.mouseClick(area.windowHandle(), Qt.MouseButton.LeftButton,
                             pos=area.mapFromGlobal(center))
            self.app.processEvents()
            self.assertEqual(panel.rows[1][2]._reserved_lines, expected)
            self.assertEqual(panel.rows[2][2]._reserved_lines, 1)

    def test_fresh_profile_previews_on_cursor_board_and_keeps_opt_out(self):
        from nocturne.gui.window import MainWindow

        with tempfile.TemporaryDirectory() as directory:
            window = MainWindow(Path(directory))
            try:
                window.show()
                self.app.processEvents()
                self.assertTrue(window.cursor_preview_action.isChecked())
                before = window.game.board.fen()
                position = window.game.board.copy()
                move = position.parse_uci("e2e4")
                position.push(move)
                window._show_move_preview("candidate", position, move, "Candidate preview")
                self.assertTrue(window.hover_preview.isVisible())
                self.assertGreaterEqual(window.hover_preview.board.width(), 320)
                self.assertEqual(window.board_view.display_board.fen(), before)
                self.assertEqual(window.hover_preview.board.display_board.fen(), position.fen())
                window._set_cursor_preview(False)
            finally:
                window.close()
                window.deleteLater()
                QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
                self.app.processEvents()
            reopened = MainWindow(Path(directory))
            try:
                self.assertFalse(reopened.cursor_preview_action.isChecked())
            finally:
                reopened.close()
                reopened.deleteLater()
                QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
                self.app.processEvents()

    def test_wheel_keeps_score_visible_and_switching_candidates_resets_progress(self):
        panel = CandidatePanel(MoveText(auto_fit=True))
        self.addCleanup(panel.close)
        panel.resize(320, 200)
        panel.set_multipv(2)
        info = dict(depth=18, seldepth=25, score_type="cp", score_value=22, score=22,
                    nodes=1000, pv=["g1f3", "g8f6", "f3g1", "f6g8"] * 12,
                    san=["Nf3", "Nf6", "Ng1", "Ng8"] * 12)
        for rank in (1, 2):
            panel.update_line(info | {"multipv": rank}, 1)
        panel.show()
        self.app.processEvents()
        moves = panel.rows[1][2]
        for _ in range(10):
            event = QWheelEvent(QPointF(8, 8), QPointF(8, 8), QPoint(), QPoint(0, -120),
                                Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier,
                                Qt.ScrollPhase.NoScrollPhase, False)
            QApplication.sendEvent(moves.viewport(), event)
        self.assertEqual(moves.wheel_preview_ply, 10)
        self.assertEqual(moves.verticalScrollBar().value(), 0)
        self.assertGreaterEqual(moves.cursorRect(moves.document().find("+0.22")).top(), 0)
        # Exercise a candidate change even if a platform misses viewport Leave.
        panel.rows[2][2]._highlight(QUrl("move:1"))
        self.assertIsNone(moves.wheel_preview_ply)
        self.assertIsNone(moves._hovered)
        moves._highlight(QUrl("move:1"))
        self.assertEqual(moves._hovered, 1)
        self.assertIsNone(moves.wheel_preview_ply)

    def test_narrow_engine_page_keeps_controls_and_maia_percentages_in_view(self):
        from nocturne.gui.window import MainWindow

        with tempfile.TemporaryDirectory() as directory:
            window = MainWindow(Path(directory))
            try:
                window.timer.stop()
                window.autosave_timer.stop()
                window._analysis_enabled = False
                window.analysis_mode = True
                window.resize(1024, 660)
                window.show()
                window._refresh()
                info = dict(depth=18, seldepth=25, score_type="cp", score_value=22, score=22,
                            nodes=1000, pv=["g1f3"], san=["Nf3"])
                window.candidates.update_line(info, 1)
                window._maia_changed({"1800": {"g1f3": 0.4}})
                for light in (False, True):
                    window.config["light"] = light
                    window._apply_settings()
                    window.engine_state.setText("Stockfish dev-20261017-effdc3fd · saved analysis")
                    QTest.qWait(60)
                    viewport = window.panel.viewport()
                    self.assertEqual(window.panel_body.width(), viewport.width())
                    for widget in (window.maia_controls.settings_button, window.maia_controls.rating,
                                   window.eval_label, window.candidates.maia_labels[1]):
                        left = widget.mapTo(viewport, QPoint(0, 0)).x()
                        self.assertGreaterEqual(left, 0)
                        self.assertLessEqual(left + widget.width(), viewport.width(),
                                             f"{type(widget).__name__}: x={left}, width={widget.width()}, viewport={viewport.width()}")
                    self.assertIn("dev-20261017-effdc3fd", window.engine_state.text())
                    status = window.maia_controls.status
                    status.setText("Ready")
                    self.app.processEvents()
                    row_y = window.candidates.mapTo(viewport, QPoint(0, 0)).y()
                    message = "Maia is waiting for this position's complete local human-move prediction policy."
                    status.setText(message)
                    self.app.processEvents()
                    self.assertEqual(window.candidates.mapTo(viewport, QPoint(0, 0)).y(), row_y)
                    self.assertEqual(status.toolTip(), message)
            finally:
                window.close()
                window.deleteLater()
                self.app.processEvents()
