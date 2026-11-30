"""High-DPI vector chessboard with drag, click, animation and annotations."""

from __future__ import annotations

import math
from collections import defaultdict

from PySide6.QtCore import QEasingCurve, QPointF, QRectF, QSize, Qt, QVariantAnimation, Signal
from PySide6.QtGui import QColor, QFont, QIcon, QMouseEvent, QPainter, QPainterPath, QPainterPathStroker, QPen, QPixmap, QPolygonF
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QMenu, QWidget

from ..core.board import Board, Move, PIECE_CHARS, SQUARES
from ..pieces import DEFAULT_PIECE_SET, PIECE_SET_NAMES, piece_path as asset_path
from ..settings import BOARD_ARROW_PAIRS, LICHESS_ARROW_LAYOUTS
from .wheel import WheelSteps
from .maia_colors import curve_colors
from .theme import BOARD_THEMES, palette

ARROW_SOURCE_COLORS = {"Stockfish": "#2866ad", "Leela": "#9b4168", "Maia": "#a96317"}


def _lichess_chance(score):
    kind, value, _ = score
    if kind == "mate":
        cp = math.copysign((21 - min(10, abs(value))) * 100, value)
    else:
        cp = max(-1000, min(1000, value))
    return (1 + math.tanh(0.00184104 * cp)) / 2


def _nibbler_expectation(score):
    kind, value, wdl = score
    if kind == "mate":
        return float(value > 0)
    if wdl:
        estimate = (wdl[0] + wdl[1] / 2) / 1000
    else:
        estimate = 1 / (1 + 10 ** (-max(-2000, min(2000, value)) / 400))
    return max(0.001, min(0.999, estimate))


def candidate_loss_color(loss_cp: int, green_cp: int, yellow_cp: int) -> QColor:
    """Return the subdued translucent category color for candidate loss."""
    if loss_cp <= green_cp:
        return QColor(71, 176, 117, 158)
    if loss_cp <= yellow_cp:
        return QColor(218, 171, 74, 158)
    return QColor(211, 91, 89, 158)


class BoardWidget(QWidget):
    move_requested = Signal(object)
    wheel_navigated = Signal(int)
    manual_input = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(330, 330)
        self.setMouseTracking(True)
        self.board = Board()
        self.preview_board: Board | None = None
        self.preview_last_move: Move | None = None
        self.preview_caption = ""
        self.flipped = False
        self.coordinates = True
        self.theme = "Classic"
        self.wheel_navigation = True
        self._wheel_steps = WheelSteps()
        self.light = False
        self.interactive = True
        self.animations = False
        self.overlays = True
        self.last_move: Move | None = None
        self.best_move: Move | None = None
        self.game_move: Move | None = None
        self._position_revision = 0
        self.recommendations = []
        self.recommendation_losses = {}
        self.recommendation_scores = {}
        self.candidate_loss_arrows = False
        self.candidate_arrow_green_cp = 20
        self.candidate_arrow_yellow_cp = 50
        self._candidate_arrow_color = None
        self.inferior_ranks = set()
        self.recommendation_fen = None
        self.smart_move = False
        self.maia_recommendations = []
        self.leela_recommendations = []
        self.arrow_layout = "classic"
        self.maia_recommendation_fen = None
        self.maia_arrows_enabled = True
        self.candidate_style = "lines"
        self.branch_moves = []
        self.selected: int | None = None
        self.legal: list[Move] = list(self.board.legal_moves())
        self.legal_by_uci = {move.uci(): move for move in self.legal}
        self.arrows: set[tuple[int, int]] = set()
        self.marks: set[int] = set()
        self._right_from: int | None = None
        self._pressed: int | None = None
        self._press_pos = QPointF()
        self._drag_pos: QPointF | None = None
        self._anim_move: Move | None = None
        self._anim_progress = 0.0
        self._renderers = {}
        self._renderer_sets = {}
        self._piece_pixmaps = {}
        self._piece_pixmap_size = None
        self._lichess_layer_key = None
        self._lichess_layer = None
        self.piece_set = ""
        self.set_piece_set(DEFAULT_PIECE_SET)
        self._animation = QVariantAnimation(self)
        self._animation.setDuration(170)
        self._animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._animation.setStartValue(0.0)
        self._animation.setEndValue(1.0)
        self._animation.valueChanged.connect(self._animate)
        self._animation.finished.connect(self._animation_finished)
        self.setAccessibleName("Chessboard")

    def piece_directory(self):
        return asset_path(self.piece_set, 1, PIECE_CHARS).parent

    def piece_path(self, piece):
        return asset_path(self.piece_set, piece, PIECE_CHARS)

    def set_piece_set(self, name):
        name = name if name in PIECE_SET_NAMES else DEFAULT_PIECE_SET
        if name == self.piece_set:
            return
        self.piece_set = name
        if name in self._renderer_sets:
            self._renderers = self._renderer_sets[name]
            self.update()
            return
        renderers = {}
        for color in (1, -1):
            for kind in range(1, 7):
                path = str(self.piece_path(color * kind))
                renderers[color * kind] = QSvgRenderer(path, self)
        self._renderer_sets[name] = self._renderers = renderers
        self.update()

    def sizeHint(self):
        return QSize(690, 690)

    def _geometry(self) -> tuple[QRectF, float]:
        # Coordinates are painted over the edge squares, so only a narrow
        # breathing room for the rounded board border is needed.
        edge = max(0, min(self.width(), self.height()) - 12)
        return QRectF((self.width() - edge) / 2, (self.height() - edge) / 2, edge, edge), edge / 8

    def square_rect(self, square: int, geometry=None) -> QRectF:
        rect, unit = self._geometry() if geometry is None else geometry
        file, rank = square & 7, square >> 4
        col, row = (7 - file, rank) if self.flipped else (file, 7 - rank)
        return QRectF(rect.x() + col * unit, rect.y() + row * unit, unit, unit)

    def square_at(self, point: QPointF) -> int | None:
        rect, unit = self._geometry()
        if not rect.contains(point):
            return None
        col, row = int((point.x() - rect.x()) / unit), int((point.y() - rect.y()) / unit)
        if not 0 <= col < 8 or not 0 <= row < 8:
            return None
        file, rank = (7 - col, row) if self.flipped else (col, 7 - row)
        return rank * 16 + file

    def set_position(self, board: Board, last_move: Move | None = None, animate=False):
        self._position_revision += 1
        self.clear_preview()
        self._animation.stop()
        self._anim_move = None
        self.board, self.last_move = board, last_move
        self.selected = self._pressed = None
        self._drag_pos = None
        self.legal = list(board.legal_moves())
        self.legal_by_uci = {move.uci(): move for move in self.legal}
        self.maia_recommendations = []
        self.leela_recommendations = []
        self.maia_recommendation_fen = None
        self.best_move = None
        self.game_move = None
        self.recommendations = []
        self.recommendation_losses = {}
        self.recommendation_scores = {}
        self.inferior_ranks = set()
        self.recommendation_fen = None
        self.branch_moves = []
        if animate and last_move and self.animations:
            self._anim_move = last_move
            self._animation.start()
        self.update()

    def set_recommendations(self, entries, *, inferior_ranks=()):
        legal = self.legal
        seen = set()
        recommendations = []
        losses = {}
        scores = {}
        for entry in sorted(entries, key=lambda entry: entry[1]):
            move, rank, text = entry[:3]
            if move in legal and move not in seen and 1 <= rank <= 32:
                recommendations.append((move, rank, text))
                if len(entry) > 3 and isinstance(entry[3], int):
                    losses[move] = max(0, entry[3])
                if len(entry) > 4 and entry[4] is not None:
                    scores[move] = entry[4]
                seen.add(move)
        inferior = set(inferior_ranks)
        fen = self.board.fen()
        if (recommendations == self.recommendations and inferior == self.inferior_ranks
                and fen == self.recommendation_fen and losses == self.recommendation_losses
                and scores == self.recommendation_scores):
            return
        self.recommendations = recommendations
        self.recommendation_losses = losses
        self.recommendation_scores = scores
        self.inferior_ranks = inferior
        self.recommendation_fen = fen
        self.update()

    def set_candidate_loss_arrows(self, enabled, green_cp=20, yellow_cp=50):
        green_cp, yellow_cp = max(1, int(green_cp)), max(int(green_cp), int(yellow_cp))
        values = (bool(enabled), green_cp, yellow_cp)
        if values == (self.candidate_loss_arrows, self.candidate_arrow_green_cp,
                      self.candidate_arrow_yellow_cp):
            return
        (self.candidate_loss_arrows, self.candidate_arrow_green_cp,
         self.candidate_arrow_yellow_cp) = values
        self.update()

    def set_maia_recommendations(self, entries, *, enabled=True):
        """Use the same legal, position-bound targets for painting and clicking."""
        seen = set()
        recommendations = []
        for move, probability, category in sorted(entries, key=lambda entry: -entry[1]):
            if move in self.legal and move not in seen and 0.10 < probability <= 1:
                recommendations.append((move, probability, category))
                seen.add(move)
        fen = self.board.fen()
        if (recommendations == self.maia_recommendations and enabled == self.maia_arrows_enabled
                and fen == self.maia_recommendation_fen):
            return
        self.maia_recommendations = recommendations
        self.maia_arrows_enabled = enabled
        self.maia_recommendation_fen = fen
        self.update()

    def set_game_move(self, move):
        """Make the recorded continuation playable by destination click."""
        self.game_move = move if move in self.legal else None
        if self.recommendation_fen is None:
            self.recommendation_fen = self.board.fen()

    def _destination(self, move):
        return (
            self.board.display_destination(move) if hasattr(self.board, "display_destination") else move.to_sq
        )

    def _smart_request(self, square, global_pos):
        root_fen = self.board.fen()
        revision = self._position_revision
        if not self.smart_move:
            return False
        legal = self.legal
        if self.arrow_layout != "classic":
            if not self.overlays or not self.interactive or self.preview_board is not None:
                return False
            if self.arrow_layout in LICHESS_ARROW_LAYOUTS:
                candidates = [move for move, _, _ in self._lichess_arrows()]
                destinations = [move.to_sq for move in candidates]
            elif self.arrow_layout in ("nibbler", "nibbler-centipawns", "nibbler-win-percentage", "nibbler-multipv"):
                candidates = [move for move, _, _ in self._nibbler_arrows()]
                destinations = [self._nibbler_destination(move) for move in candidates]
            else:
                candidates = self._paired_arrows()
                destinations = [self._destination(move) for move in candidates]
            for move, destination in zip(candidates, destinations):
                if move in legal and destination == square:
                    self.move_requested.emit(move)
                    return True
            return False
        # Stockfish wins shared destinations; Maia supplies additional targets.
        maia = ([move for move, _, _ in sorted(self.maia_recommendations, key=lambda entry: -entry[1])
                 if move in legal and self._destination(move) == square]
                if self.overlays and self.maia_arrows_enabled and self.maia_recommendation_fen == root_fen
                else [])
        choices = [
            (m, r, t) for m, r, t in self.recommendations
            if self.recommendation_fen == root_fen and m in legal and self._destination(m) == square
        ]
        if (
            not choices
            and not maia
            and self.recommendation_fen == root_fen
            and self.game_move in legal
            and self._destination(self.game_move) == square
        ):
            move = self.game_move
            if self.interactive and self.preview_board is None:
                self.move_requested.emit(move)
            return True
        if not choices:
            maia.extend(move for move, rank in self.leela_recommendations
                        if move in legal and self._destination(move) == square)
        if not maia and not choices:
            return False
        move = min(choices, key=lambda item: item[1])[0] if choices else maia[0]
        if (
            self.board.fen() != root_fen
            or self._position_revision != revision
            or not self.interactive
            or self.preview_board is not None
            or move not in list(self.board.legal_moves())
        ):
            return True
        # A recommendation includes its promotion choice. Manual moves still
        # use the piece chooser in _request.
        self.move_requested.emit(move)
        return True

    @property
    def display_board(self):
        return self.preview_board if self.preview_board is not None else self.board

    def show_preview(self, board: Board, last_move: Move | None = None, caption="Preview"):
        self.preview_board = board
        self.preview_last_move = last_move
        self.preview_caption = caption
        self.update()

    def clear_preview(self):
        self.preview_board = None
        self.preview_last_move = None
        self.preview_caption = ""
        self.update()

    def _animate(self, value):
        self._anim_progress = float(value)
        self.update()

    def _animation_finished(self):
        self._anim_move = None
        self.update()

    def flip(self):
        self.flipped = not self.flipped
        self.update()

    def clear_annotations(self):
        self.arrows.clear()
        self.marks.clear()
        self.update()

    def _piece(self, painter: QPainter, piece: int, rect: QRectF):
        # Rasterize once per piece at the current physical size. Keep only the
        # current size/set so resizing cannot grow the cache without bound.
        ratio = painter.device().devicePixelRatioF()
        size = (self.piece_set, math.ceil(rect.width() * ratio),
                math.ceil(rect.height() * ratio), ratio)
        if self._piece_pixmap_size != size:
            self._piece_pixmaps.clear()
            self._piece_pixmap_size = size
        pixmap = self._piece_pixmaps.get(piece)
        if pixmap is None:
            pixmap = QPixmap(size[1], size[2])
            pixmap.fill(Qt.GlobalColor.transparent)
            raster = QPainter(pixmap)
            self._renderers[piece].render(raster, QRectF(0, 0, size[1], size[2]))
            raster.end()
            pixmap.setDevicePixelRatio(ratio)
            self._piece_pixmaps[piece] = pixmap
        painter.drawPixmap(rect, pixmap, QRectF(pixmap.rect()))

    def _arrow(self, painter: QPainter, src: int, dst: int, color: QColor, unit: float, *, subtle=False):
        if src == dst:
            return
        a, b = self.square_rect(src).center(), self.square_rect(dst).center()
        dx, dy = b.x() - a.x(), b.y() - a.y()
        distance = math.hypot(dx, dy)
        dx, dy = dx / distance, dy / distance
        width = max(2.0, unit * 0.060) if subtle else unit * 0.115
        head_length = unit * (0.22 if subtle else 0.37)
        head_width = unit * (0.13 if subtle else 0.20)
        if subtle:
            a += QPointF(dx, dy) * (unit * 0.25)
        end = b - QPointF(dx, dy) * (head_length * 0.85 if subtle else unit * 0.20)
        painter.setPen(QPen(color, width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        painter.drawLine(a, end)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(color)
        base = b - QPointF(dx, dy) * head_length
        normal = QPointF(-dy, dx) * head_width
        painter.drawPolygon(QPolygonF([b, base + normal, base - normal]))

    def _stockfish_arrow(self, painter, src, dst, unit, *, top=False, color=None,
                         brush_width=None, shortened=False):
        """Paint a round shaft and triangular marker as a single translucent shape."""
        if src == dst:
            return
        start = self.square_rect(src).center()
        target = self.square_rect(dst).center()
        delta = target - start
        length = math.hypot(delta.x(), delta.y())
        width = unit * (brush_width if brush_width is not None else 15 if top else 10) / 64
        end = length - unit * (20 if shortened else 10) / 64
        shaft = QPainterPath()
        shaft.moveTo(0, 0)
        shaft.lineTo(end, 0)
        stroker = QPainterPathStroker()
        stroker.setWidth(width)
        stroker.setCapStyle(Qt.PenCapStyle.RoundCap)
        # SVG marker: M0,0 V4 L3,2 Z, refX=2.05, refY=2.
        head = QPainterPath()
        head.moveTo(end - 2.05 * width, -2 * width)
        head.lineTo(end - 2.05 * width, 2 * width)
        head.lineTo(end + 0.95 * width, 0)
        head.closeSubpath()
        painter.save()
        painter.translate(start)
        painter.rotate(math.degrees(math.atan2(delta.y(), delta.x())))
        # Fill one silhouette so shaft/head overlap cannot darken the arrow.
        painter.setPen(Qt.PenStyle.NoPen)
        color = color or self._candidate_arrow_color
        painter.setBrush(color or (QColor(0, 48, 136, 102) if top else QColor(74, 74, 74, 102)))
        painter.drawPath(stroker.createStroke(shaft).united(head))
        painter.restore()

    def _maia_rod_entries(self):
        colors = curve_colors(self.light)
        if self.leela_recommendations:
            return [(move, rank, colors[(rank - 1) % len(colors)])
                    for move, rank in self.leela_recommendations]
        ranked = sorted(self.maia_recommendations, key=lambda entry: -entry[1])
        return [(move, index + 1, colors[index % len(colors)])
                for index, (move, probability, _) in enumerate(ranked) if probability > 0.10]

    def _draw_maia_rods(self, painter, unit):
        entries = self._maia_rod_entries()
        best_rank = {}
        for move, rank, _ in entries:
            destination = self._destination(move)
            best_rank[destination] = min(rank, best_rank.get(destination, rank))
        for move, rank, marker in reversed(entries):
            color = QColor(marker)
            color.setAlpha(225)
            start = self.square_rect(move.from_sq).center()
            end = self.square_rect(self._destination(move)).center()
            delta = end - start
            length = math.hypot(delta.x(), delta.y())
            if length:
                start += delta * (unit * 0.25 / length)
            painter.setPen(QPen(color, max(2.0, unit * 0.065), Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            painter.drawLine(start, end)
        # Keep the most likely badge visible when two moves share a target.
        badges = []
        for move, rank, marker in reversed(entries):
            if best_rank[self._destination(move)] != rank:
                continue
            center = self.square_rect(self._destination(move)).center()
            diameter = max(15.0, unit * 0.27)
            badge = QRectF(center.x() - diameter / 2, center.y() - diameter / 2, diameter, diameter)
            badges.append(badge)
            color = QColor(marker)
            color.setAlpha(250)
            painter.setBrush(color)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(badge)
            painter.setPen(QColor("#17251d" if color.lightnessF() > .45 else "#ffffff"))
            font = QFont("Segoe UI")
            font.setPixelSize(max(9, int(unit * 0.15)))
            painter.setFont(font)
            painter.drawText(badge, Qt.AlignmentFlag.AlignCenter, str(rank))
        return badges

    def _stockfish_entries(self):
        return self.recommendations or ([(self.best_move, 1, "")] if self.best_move else [])

    def _lichess_arrows(self):
        best = None
        for move, _, _ in self._stockfish_entries():
            score = self.recommendation_scores.get(move)
            chance = _lichess_chance(score) if score is not None else None
            if best is None:
                best = chance if chance is not None else 0.5
                yield move, 15, QColor(0, 48, 136, 102)
            else:
                loss = best - chance if chance is not None else 0
                if 0 <= loss < 0.2:
                    width = math.floor(12.5 - loss * 50)
                    yield move, width, QColor(74, 74, 74, 102)

    def _draw_lichess_arrows(self, painter, unit):
        entries = list(self._lichess_arrows())
        if not entries:
            return
        rect, _ = self._geometry()
        ratio = painter.device().devicePixelRatioF()
        key = (rect, ratio, self.flipped, frozenset(self.arrows),
               tuple((move, width, color.rgba()) for move, width, color in entries))
        if key != self._lichess_layer_key:
            self._lichess_layer = self._render_lichess_layer(entries, rect, ratio, unit)
            self._lichess_layer_key = key
        painter.save()
        painter.setOpacity(0.6)
        painter.drawPixmap(rect.topLeft(), self._lichess_layer)
        painter.restore()
        for move, _, _ in entries:
            if move.promotion:
                square = self.square_rect(move.to_sq)
                square.adjust(unit * 0.1, unit * 0.1, -unit * 0.1, -unit * 0.1)
                painter.save()
                painter.setOpacity(0.3)
                self._renderers[self.board.turn * move.promotion].render(painter, square)
                painter.restore()
        if self.arrow_layout == "lichess-ranked":
            self._draw_lichess_ranks(painter, entries, rect, unit)
        elif self.arrow_layout == "lichess-evaluation":
            colors = self._nibbler_candidate_colors(move for move, _, _ in entries)
            self._draw_stockfish_badges(painter, [
                (move, move.to_sq, color) for (move, _, _), (color, _) in zip(entries, colors)
            ], unit)

    def _draw_lichess_ranks(self, painter, entries, rect, unit):
        size = max(15.0, min(26.0, unit * 0.23))
        font = QFont("Segoe UI")
        font.setWeight(QFont.Weight.DemiBold)
        font.setPixelSize(max(9, min(16, round(unit * 0.14))))
        painter.setFont(font)
        metrics = painter.fontMetrics()
        placements = self._lichess_rank_positions(entries, rect, unit, size, metrics)
        colors = self._nibbler_candidate_colors(move for move, _, _ in entries)
        for rank, badge in placements:
            painter.setPen(QPen(QColor(35, 41, 44, 165), 0.8))
            painter.setBrush(colors[rank - 1][0])
            painter.drawRoundedRect(badge, size / 2, size / 2)
            painter.setPen(QColor("#171c1e"))
            painter.drawText(badge, Qt.AlignmentFlag.AlignCenter, str(rank))

    def _stockfish_badge_label(self, move):
        score = self.recommendation_scores.get(move)
        if score is None:
            return "?"
        kind, value, _ = score
        value *= self.board.turn
        if kind == "mate":
            return f"{'-' if value < 0 else ''}M{abs(value)}"
        if value > 999:
            return "9.99+"
        if value < -999:
            return "-9.99-"
        return f"{value / 100:+.2f}"

    def _draw_stockfish_badges(self, painter, entries, unit, *, inset=0, occupied=()):
        font = QFont("Segoe UI")
        font.setWeight(QFont.Weight.DemiBold)
        font.setPixelSize(max(10, min(15, round(unit * 0.15))))
        painter.setFont(font)
        metrics = painter.fontMetrics()
        bounds = self._geometry()[0].adjusted(3, 3, -3, -3)
        rod_badges = occupied
        occupied = list(occupied)
        for move, destination, color in entries:
            if move.from_sq == destination:
                continue
            label = self._stockfish_badge_label(move)
            size = max(24.0, unit * 0.28, metrics.horizontalAdvance(label) + 9)
            start = self.square_rect(move.from_sq).center()
            target = self.square_rect(destination).center()
            delta = target - start
            direction = delta / math.hypot(delta.x(), delta.y())
            distance = inset * unit
            for rod in rod_badges:
                if rod.contains(target):
                    clearance = (size + rod.width()) / 2 + 2
                    distance = max(distance, clearance / max(abs(direction.x()), abs(direction.y())))
                    break
            badge = self._place_arrow_badge(target - direction * distance, direction, size, size, bounds, occupied)
            painter.setPen(QPen(QColor(35, 41, 44, 175), 0.8))
            painter.setBrush(color)
            painter.drawEllipse(badge)
            painter.setPen(QColor("#171c1e" if color.lightnessF() > 0.48 else "#ffffff"))
            painter.drawText(badge, Qt.AlignmentFlag.AlignCenter, label)

    @staticmethod
    def _place_arrow_badge(anchor, direction, width, height, bounds, occupied):
        normal = QPointF(-direction.y(), direction.x())
        step = max(width, height) + 2
        offsets = ((0, 0), (0, 1), (0, -1), (-1, 0), (-1, 1), (-1, -1), (1, 0), (1, 1), (1, -1),
                   (-2, 0), (-2, 1), (-2, -1), (0, 2), (0, -2), (2, 0), (2, 1), (2, -1),
                   (-1, 2), (-1, -2), (1, 2), (1, -2))
        for along, across in offsets:
            center = anchor + (direction * along + normal * across) * step
            left = min(max(center.x() - width / 2, bounds.left()), bounds.right() - width)
            top = min(max(center.y() - height / 2, bounds.top()), bounds.bottom() - height)
            badge = QRectF(left, top, width, height)
            gap = badge.adjusted(-1, -1, 1, 1)
            if all(not gap.intersects(other) for other in occupied):
                break
        occupied.append(badge)
        return badge

    def _lichess_rank_positions(self, entries, rect, unit, size, metrics):
        destinations = defaultdict(int)
        for move, _, _ in entries:
            destinations[move.to_sq] += 1
        bounds = rect.adjusted(3, 3, -3, -3)
        placements = []
        occupied = []
        for rank, (move, _, _) in enumerate(entries, 1):
            start = self.square_rect(move.from_sq).center()
            end = self.square_rect(move.to_sq).center()
            delta = end - start
            length = math.hypot(delta.x(), delta.y())
            if not length:
                continue
            direction = delta / length
            anchor = end - direction * unit * (0.29 if destinations[move.to_sq] > 1 else 0.0)
            width = max(size, metrics.horizontalAdvance(str(rank)) + 5)
            badge = self._place_arrow_badge(anchor, direction, width, size, bounds, occupied)
            placements.append((rank, badge))
        return placements

    def _render_lichess_layer(self, entries, rect, ratio, unit):
        directions = defaultdict(set)
        for source, destination in [*((move.from_sq, move.to_sq) for move, _, _ in entries), *self.arrows]:
            delta = self.square_rect(destination).center() - self.square_rect(source).center()
            if source != destination:
                slot = math.floor(math.atan2(delta.y(), delta.x()) * 8 / math.pi + 0.5) % 16
                directions[destination].add(slot)
        # Lichess fades the SVG overlay as a whole after applying each brush's opacity.
        layer = QPixmap(math.ceil(rect.width() * ratio), math.ceil(rect.height() * ratio))
        layer.setDevicePixelRatio(ratio)
        layer.fill(Qt.GlobalColor.transparent)
        arrows = QPainter(layer)
        arrows.setRenderHint(QPainter.RenderHint.Antialiasing)
        arrows.translate(-rect.topLeft())
        for move, width, color in entries:
            slots = directions[move.to_sq]
            shortened = any((slot + step) % 16 in slots for slot in slots for step in (1, 2, 3))
            self._stockfish_arrow(arrows, move.from_sq, move.to_sq, unit, color=color,
                                  brush_width=width, shortened=shortened)
        arrows.end()
        return layer

    def _nibbler_candidate_colors(self, moves):
        best_value = None
        colors = []
        for index, move in enumerate(moves):
            score = self.recommendation_scores.get(move)
            value = _nibbler_expectation(score) if score is not None else None
            if index == 0:
                best_value = value
            loss = round(best_value - value, 12) if best_value is not None and value is not None else 0
            color = "#66aaaa" if index == 0 else "#66aa66" if loss < 0.02 else "#cccc66" if loss < 0.04 else "#cc6666"
            colors.append((QColor(color), loss))
        return colors

    def _nibbler_arrows(self):
        entries = self._stockfish_entries()
        colors = self._nibbler_candidate_colors(move for move, _, _ in entries)
        for (move, rank, _), (color, loss) in zip(entries, colors):
            if self.arrow_layout == "nibbler-multipv":
                yield move, color, str(rank)
                continue
            if loss >= 0.10:
                continue
            label = self._stockfish_badge_label(move)
            score = self.recommendation_scores.get(move)
            if score and self.arrow_layout == "nibbler-win-percentage":
                value = _nibbler_expectation(score)
                label = str(min(99 if value < 1 else 100, math.floor(value * 100 + 0.5)))
            elif score and self.arrow_layout == "nibbler-centipawns" and score[0] == "cp":
                value = score[1] * self.board.turn
                if abs(value) <= 999:
                    label = str(value)
            yield move, color, label

    def _nibbler_destination(self, move):
        if getattr(self.board, "chess960", False) and self.board.cells[move.to_sq] * self.board.turn > 0:
            return move.to_sq
        return self._destination(move)

    def _draw_nibbler_arrows(self, painter, unit):
        paths = []
        markers = {}
        multipv = self.arrow_layout == "nibbler-multipv"
        shaft = max(2.0, unit * 0.046) if multipv else 8
        radius = max(8.0, unit * 0.14) if multipv else max(12.0, unit * 0.14)
        for move, color, label in self._nibbler_arrows():
            destination = self._nibbler_destination(move)
            start = self.square_rect(move.from_sq).center()
            target = self.square_rect(destination).center()
            if getattr(self.board, "chess960", False) and self.board.cells[move.to_sq] * self.board.turn > 0:
                target += QPointF(math.copysign(unit / 2, start.x() - target.x()), 0)
            if start != target:
                paths.append((start, target, color))
                markers.setdefault(destination, (target, color, label))
        paths.sort(key=lambda path: (path[0] - path[1]).manhattanLength(), reverse=True)
        for start, target, color in paths:
            stroke = QColor(color)
            if multipv:
                stroke.setAlpha(170)
            painter.setPen(QPen(stroke, shaft, Qt.PenStyle.SolidLine, Qt.PenCapStyle.FlatCap))
            painter.drawLine(start, target)
        font = QFont("Arial" if multipv else "Segoe UI")
        font.setWeight(QFont.Weight.Normal if multipv else QFont.Weight.DemiBold)
        font.setPixelSize(max(9, round(unit * 0.156)) if multipv else max(10, min(15, round(unit * 0.15))))
        painter.setFont(font)
        metrics = painter.fontMetrics()
        for target, color, label in markers.values():
            marker_radius = max(radius, (metrics.horizontalAdvance(label) + (8 if multipv else 9)) / 2)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(color)
            painter.drawEllipse(target, marker_radius, marker_radius)
            painter.setPen(Qt.GlobalColor.black)
            diameter = marker_radius * 2
            badge = QRectF(target.x() - marker_radius, target.y() - marker_radius + 1, diameter, diameter)
            painter.drawText(badge, Qt.AlignmentFlag.AlignCenter, label)

    def _paired_arrows(self):
        picks = {
            "Stockfish": [(move, rank) for move, rank, _ in self._stockfish_entries()],
            "Leela": self.leela_recommendations,
            "Maia": [(move, rank) for rank, (move, _, _) in enumerate(self.maia_recommendations, 1)]
            if self.maia_arrows_enabled else [],
        }
        pair = [(source, dict(reversed(picks[source]))) for source in BOARD_ARROW_PAIRS[self.arrow_layout]]
        moves = dict.fromkeys(move for source, _ in pair for move, _ in picks[source][:2])
        return {move: [(source, ranks[move]) for source, ranks in pair if move in ranks] for move in moves}

    def _paired_badge_labels(self, move, sources):
        return [(source, self._stockfish_badge_label(move) if source == "Stockfish" else str(rank))
                for source, rank in sources]

    def _draw_paired_arrows(self, painter, unit):
        arrows = self._paired_arrows()
        destinations = defaultdict(int)
        for move in arrows:
            destinations[self._destination(move)] += 1
        # Quiet alternatives go underneath. Agreement gets a single, two-color arrow.
        ordered = sorted(arrows.items(), key=lambda item: (len(item[1]), -min(rank for _, rank in item[1])))
        badges = []
        occupied = []
        for move, sources in ordered:
            destination = self._destination(move)
            if move.from_sq == destination:
                continue
            start = self.square_rect(move.from_sq).center()
            delta = self.square_rect(destination).center() - start
            length = math.hypot(delta.x(), delta.y())
            direction = delta / length
            badge_center = start + delta
            if destinations[destination] > 1:
                badge_center -= direction * unit * 0.26
            tip = length - unit * (0.44 if destinations[destination] > 1 else 0.22)
            leader = any(rank == 1 for _, rank in sources)
            shared = len(sources) == 2
            width = unit * (0.081 if shared else 0.067 if leader else 0.043)
            head = unit * (0.147 if shared else 0.133 if leader else 0.097)
            neck = tip - unit * (0.24 if leader else 0.19)
            tail = unit * 0.30
            shape = QPolygonF([
                QPointF(tail, -width), QPointF(neck, -width), QPointF(neck, -head),
                QPointF(tip, 0), QPointF(neck, head), QPointF(neck, width), QPointF(tail, width),
            ])
            painter.save()
            painter.translate(start)
            painter.rotate(math.degrees(math.atan2(delta.y(), delta.x())))
            painter.setPen(Qt.PenStyle.NoPen)
            for index, (source, rank) in enumerate(sources):
                color = QColor(ARROW_SOURCE_COLORS[source])
                color.setAlpha(230 if rank == 1 or shared else 166)
                painter.setBrush(color)
                if shared:
                    painter.save()
                    painter.setClipRect(QRectF(0, -unit if index == 0 else 0, length, unit),
                                        Qt.ClipOperation.IntersectClip)
                painter.drawPolygon(shape)
                if shared:
                    painter.restore()
            outline = QColor("#fff2df")
            outline.setAlpha(172 if leader else 120)
            painter.setPen(QPen(outline, max(0.8, unit * 0.015), Qt.PenStyle.SolidLine,
                                Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawPolygon(shape)
            painter.restore()
            badges.append((badge_center, direction, self._paired_badge_labels(move, sources)))

        # Place the stronger and shared badges first when different moves end on one square.
        bounds = self._geometry()[0].adjusted(3, 3, -3, -3)
        diameter = max(16.0, unit * 0.27)
        font = QFont("Segoe UI")
        font.setBold(True)
        font.setPixelSize(max(9, min(15, round(unit * 0.154))))
        painter.setFont(font)
        metrics = painter.fontMetrics()
        for center, direction, labels in reversed(badges):
            shared = len(labels) > 1
            widths = [max(diameter * (0.925 if shared else 1), metrics.horizontalAdvance(label) + 10)
                      for _, label in labels]
            width = sum(widths)
            bubble = self._place_arrow_badge(center, direction, width, diameter if shared else width,
                                             bounds, occupied)
            self._draw_paired_badge(painter, bubble, labels, widths)

    @staticmethod
    def _draw_paired_badge(painter, bubble, labels, widths):
        shape = QPainterPath()
        radius = bubble.height() / 2
        shape.addRoundedRect(bubble, radius, radius)
        painter.save()
        painter.setClipPath(shape, Qt.ClipOperation.IntersectClip)
        left = bubble.left()
        for (source, label), width in zip(labels, widths):
            part = QRectF(left, bubble.top(), width, bubble.height())
            painter.fillRect(part, QColor(ARROW_SOURCE_COLORS[source]))
            painter.setPen(Qt.GlobalColor.white)
            painter.drawText(part, Qt.AlignmentFlag.AlignCenter, label)
            left += width
        painter.restore()
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor("#fff2df"), 1))
        painter.drawPath(shape)

    @staticmethod
    def last_move_color(base):
        # Keep the square's hue/saturation. Move HSV brightness by ten points,
        # darkening pale squares and lightening dark ones, independent of theme.
        color = QColor(base)
        hue, saturation, value, alpha = color.getHsvF()
        value = max(0.0, min(1.0, value + (-0.10 if value >= 0.5 else 0.10)))
        color.setHsvF(hue, saturation, value, alpha)
        return color

    def wheelEvent(self, event):
        if not self.wheel_navigation or self.square_at(event.position()) is None:
            return super().wheelEvent(event)
        steps = self._wheel_steps.consume(event)
        if steps is None:
            return super().wheelEvent(event)
        event.accept()
        if steps:
            self.wheel_navigated.emit(steps)

    def leaveEvent(self, event):
        self._wheel_steps.reset()
        super().leaveEvent(event)

    def paintEvent(self, event):
        board = self.display_board
        preview = self.preview_board is not None
        last_move = self.preview_last_move if preview else self.last_move
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        geometry = self._geometry()
        rect, unit = geometry
        painter.setPen(Qt.PenStyle.NoPen)
        colors = palette(self.light)
        painter.setBrush(QColor(colors["border"]))
        painter.drawRoundedRect(rect.adjusted(-3, -3, 3, 3), 10, 10)
        clip = QPainterPath()
        clip.addRoundedRect(rect, 8, 8)
        painter.save()
        painter.setClipPath(clip)
        light, dark = map(QColor, BOARD_THEMES.get(self.theme, BOARD_THEMES["Classic"]))
        squares = [(square, self.square_rect(square, geometry)) for square in SQUARES]
        for square, square_rect in squares:
            base = dark if ((square >> 4) + (square & 7)) % 2 == 0 else light
            if last_move and square in (last_move.from_sq, last_move.to_sq):
                base = self.last_move_color(base)
            painter.fillRect(square_rect, base)
            if not preview and square in self.marks:
                painter.fillRect(square_rect, QColor(114, 150, 180, 120))
            if not preview and square == self.selected:
                painter.fillRect(square_rect, QColor(232, 185, 72, 110))
                painter.setPen(QPen(QColor("#e2b75c"), 3))
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.drawRect(square_rect.adjusted(1.5, 1.5, -1.5, -1.5))
                painter.setPen(Qt.PenStyle.NoPen)
        if board.in_check():
            king = board.kings[0 if board.turn == 1 else 1]
            painter.fillRect(self.square_rect(king), QColor(207, 74, 68, 160))
        if not preview and self.selected is not None:
            for move in self.legal:
                if move.from_sq != self.selected:
                    continue
                target = self.square_rect(move.to_sq)
                if self.board.is_capture(move):
                    painter.setPen(QPen(QColor(30, 30, 30, 150), unit * 0.09))
                    painter.setBrush(Qt.BrushStyle.NoBrush)
                    painter.drawEllipse(target.adjusted(unit * 0.06, unit * 0.06, -unit * 0.06, -unit * 0.06))
                else:
                    painter.setPen(Qt.PenStyle.NoPen)
                    painter.setBrush(QColor(30, 30, 30, 95))
                    painter.drawEllipse(target.center(), unit * 0.135, unit * 0.135)
        for square, square_rect in squares:
            piece = board.cells[square]
            if not piece or (not preview and self._drag_pos is not None and square == self._pressed):
                continue
            if not preview and self._anim_move and square == self._anim_move.to_sq:
                continue
            self._piece(painter, piece, square_rect)
        if not preview and self._anim_move:
            a = self.square_rect(self._anim_move.from_sq).topLeft()
            b = self.square_rect(self._anim_move.to_sq).topLeft()
            pos = a + (b - a) * self._anim_progress
            piece = self.board.cells[self._anim_move.to_sq]
            if piece:
                self._piece(painter, piece, QRectF(pos.x(), pos.y(), unit, unit))
        # Stockfish uses the familiar Lichess arrows; Maia's colored rods and
        # likelihood ranks sit above them when both models suggest a move.
        if not preview and self.overlays and self.arrow_layout == "classic":
            stockfish_badges = []
            for move, rank, _ in reversed(self._stockfish_entries()):
                loss = self.recommendation_losses.get(move)
                color = (candidate_loss_color(loss, self.candidate_arrow_green_cp,
                                              self.candidate_arrow_yellow_cp)
                         if self.candidate_loss_arrows and loss is not None else None)
                self._candidate_arrow_color = color
                destination = self._destination(move)
                self._stockfish_arrow(painter, move.from_sq, destination, unit, top=rank == 1)
                badge_color = QColor(color or ("#2866ad" if rank == 1 else "#595f65"))
                badge_color.setAlpha(245)
                stockfish_badges.append((move, destination, badge_color))
            self._candidate_arrow_color = None
        for src, dst in () if preview else self.arrows:
            self._arrow(painter, src, dst, QColor(232, 175, 79, 200), unit)
        if not preview and self.overlays and self.arrow_layout == "classic":
            for move in self.branch_moves:
                self._arrow(painter, move.from_sq, self._destination(move), QColor(153, 137, 106, 65), unit, subtle=True)
            rod_badges = (self._draw_maia_rods(painter, unit)
                          if self.maia_arrows_enabled or self.leela_recommendations else ())
            self._draw_stockfish_badges(painter, stockfish_badges[::-1], unit, inset=0.43,
                                        occupied=rod_badges)
        if not preview and self.overlays:
            if self.arrow_layout in LICHESS_ARROW_LAYOUTS:
                self._draw_lichess_arrows(painter, unit)
            elif self.arrow_layout in ("nibbler", "nibbler-centipawns", "nibbler-win-percentage", "nibbler-multipv"):
                self._draw_nibbler_arrows(painter, unit)
            elif self.arrow_layout in BOARD_ARROW_PAIRS:
                self._draw_paired_arrows(painter, unit)
        if not preview and self._drag_pos is not None and self._pressed is not None:
            piece = self.board.cells[self._pressed]
            if piece:
                self._piece(
                    painter,
                    piece,
                    QRectF(self._drag_pos.x() - unit / 2, self._drag_pos.y() - unit / 2, unit, unit),
                )
        painter.restore()
        if preview:
            painter.setPen(QColor(colors["muted"]))
            painter.setFont(QFont("Segoe UI", 10))
            painter.drawText(
                QRectF(rect.x(), rect.y() - 22, rect.width(), 18),
                Qt.AlignmentFlag.AlignCenter,
                self.preview_caption,
            )
        if self.coordinates:
            font = QFont("Segoe UI")
            font.setPixelSize(max(9, int(unit * 0.14)))
            font.setBold(True)
            painter.setFont(font)
            for index in range(8):
                # Put file labels in the bottom row and rank labels on the
                # right edge, regardless of orientation, like Lichess.
                x = rect.x() + (index + 0.5) * unit
                bottom_y = rect.bottom() - unit / 2
                bottom_square = self.square_at(QPointF(x, bottom_y))
                if bottom_square is not None:
                    tile = BOARD_THEMES.get(self.theme, BOARD_THEMES["Classic"])
                    is_light = ((bottom_square >> 4) + (bottom_square & 7)) % 2 != 0
                    color = QColor(tile[1] if is_light else tile[0])
                    color.setAlpha(175)
                    painter.setPen(color)
                    painter.drawText(
                        QRectF(x - unit / 2 + 3, rect.bottom() - unit * 0.25, unit - 6, unit * 0.2),
                        Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                        chr(97 + (bottom_square & 7)),
                    )

                y = rect.y() + (index + 0.5) * unit
                edge_x = rect.right() - unit / 2
                rank_square = self.square_at(QPointF(edge_x, y))
                if rank_square is not None:
                    tile = BOARD_THEMES.get(self.theme, BOARD_THEMES["Classic"])
                    is_light = ((rank_square >> 4) + (rank_square & 7)) % 2 != 0
                    color = QColor(tile[1] if is_light else tile[0])
                    color.setAlpha(175)
                    painter.setPen(color)
                    inset = 3
                    label_rect = QRectF(rect.right() - unit * 0.24, y - unit / 2 + inset, unit * 0.2, unit * 0.2)
                    painter.drawText(label_rect, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop,
                                     str((rank_square >> 4) + 1))

        painter.end()

    def _request(self, src: int, dst: int, global_pos) -> bool:
        root_fen = self.board.fen()
        revision = self._position_revision
        candidates = [
            m for m in self.legal if m.from_sq == src and (m.to_sq == dst or self._destination(m) == dst)
        ]
        if not candidates:
            return False
        if len(candidates) > 1:
            menu = QMenu(self)
            chosen = {}
            for move in candidates:
                if move.promotion:
                    kind = PIECE_CHARS[move.promotion].lower()
                    name = {"q": "Queen", "r": "Rook", "b": "Bishop", "n": "Knight"}[kind]
                    action = menu.addAction(QIcon(str(self.piece_path(self.board.turn * move.promotion))), name)
                else:
                    from ..core.notation import san

                    action = menu.addAction(san(self.board, move))
                chosen[action] = move
            action = menu.exec(global_pos)
            if action is None:
                return False
            move = chosen[action]
        else:
            move = candidates[0]
        if (
            self.board.fen() != root_fen
            or self._position_revision != revision
            or not self.interactive
            or self.preview_board is not None
            or move not in list(self.board.legal_moves())
        ):
            return True
        self.move_requested.emit(move)
        return True

    def mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.MouseButton.LeftButton:
            self.manual_input.emit()
        if self.preview_board is not None:
            return
        square = self.square_at(event.position())
        if event.button() == Qt.MouseButton.RightButton:
            self._right_from = square
            return
        if event.button() != Qt.MouseButton.LeftButton or not self.interactive or square is None:
            return
        self._animation.stop()
        self._anim_move = None
        self.clear_annotations()
        if self.selected is not None and square != self.selected:
            if self._request(self.selected, square, event.globalPosition().toPoint()):
                return
        if self.selected is None and self._smart_request(square, event.globalPosition().toPoint()):
            return
        if self.board.cells[square] * self.board.turn > 0:
            self.selected = self._pressed = square
            self._press_pos = event.position()
        else:
            self.selected = self._pressed = None
        self.update()

    def mouseMoveEvent(self, event: QMouseEvent):
        if self.preview_board is not None:
            return
        if self._pressed is not None and event.buttons() & Qt.MouseButton.LeftButton:
            if (event.position() - self._press_pos).manhattanLength() > 5:
                self._drag_pos = event.position()
                self.update()

    def mouseReleaseEvent(self, event: QMouseEvent):
        if self.preview_board is not None:
            return
        square = self.square_at(event.position())
        if event.button() == Qt.MouseButton.RightButton:
            if self._right_from is not None and square is not None:
                if self._right_from == square:
                    self.marks.symmetric_difference_update({square})
                else:
                    self.arrows.symmetric_difference_update({(self._right_from, square)})
            self._right_from = None
        elif event.button() == Qt.MouseButton.LeftButton:
            src, dragged = self._pressed, self._drag_pos is not None
            self._pressed, self._drag_pos = None, None
            if dragged and src is not None and square is not None and src != square:
                self._request(src, square, event.globalPosition().toPoint())
        self.update()
