"""Interactive elapsed-time graph for the selected game line."""

import math

from PySide6.QtCore import QLineF, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from .hover_preview import MiniBoard
from .theme import palette


def show_move_times(game, light, parent):
    dialog = QDialog(parent)
    dialog.setWindowTitle("Move time graph")
    dialog.resize(860, 390)
    layout = QVBoxLayout(dialog)
    samples = [game.move_time(ply) for ply in range(1, len(game.moves) + 1)]
    if any(value is not None for value in samples):
        first_color = game.board.turn if game.cursor % 2 == 0 else -game.board.turn
        root = game.initial_fen.split()
        first_move = int(root[5])
        legend = QLabel('<span style="color:#73b7e6">●</span> White &nbsp; '
                        '<span style="color:#dfaa57">●</span> Black &nbsp; · &nbsp; '
                        'Hover a bar to preview · Click to go to the move')
        layout.addWidget(legend)
        content = QHBoxLayout()
        graph = MoveTimeGraph(samples, game.sans, first_color, light, first_move=first_move)
        content.addWidget(graph, 1)
        preview_column = QVBoxLayout()
        caption = QLabel("Hover a bar to preview")
        caption.setAlignment(Qt.AlignmentFlag.AlignCenter)
        preview = MiniBoard()
        preview.setMinimumSize(0, 0)
        preview.setFixedSize(200, 200)
        preview.coordinates = False
        preview.interactive = preview.animations = preview.overlays = False
        preview.theme, preview.light = parent.board_view.theme, parent.board_view.light
        preview.flipped = parent.board_view.flipped
        preview.set_piece_set(parent.board_view.piece_set)
        preview.set_position(game.board)
        preview_column.addWidget(caption)
        preview_column.addWidget(preview)
        preview_column.addStretch()
        content.addLayout(preview_column)
        layout.addLayout(content, 1)
        axis = QHBoxLayout()
        axis.addWidget(QLabel("Move number"))
        axis.addStretch()
        axis.addWidget(QLabel("Time spent per move (seconds)"))
        layout.addLayout(axis)
        nodes = list(game._line_nodes)

        def preview_move(index):
            node = game.nodes[nodes[index + 1]]
            preview.set_position(game.position_at_node(nodes[index + 1]), node.move)
            caption.setText(graph.move_label(index) + f" · {samples[index]:.1f} s")

        def open_move(index):
            dialog.done(QDialog.DialogCode.Accepted)
            parent._navigate_node(nodes[index + 1])

        graph.move_hovered.connect(preview_move)
        graph.move_selected.connect(open_move)
        graph.hover_ended.connect(lambda: caption.setText("Hover a bar to preview"))
    else:
        layout.addWidget(QLabel("No move times are available for this line."), 1)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
    buttons.rejected.connect(dialog.reject)
    layout.addWidget(buttons)
    dialog.exec()
    dialog.deleteLater()


class MoveTimeGraph(QWidget):
    move_hovered = Signal(int)
    move_selected = Signal(int)
    hover_ended = Signal()

    def __init__(self, samples, moves, first_color, light, *, first_move=1):
        super().__init__()
        self.samples = samples
        self.moves = moves
        self.first_color = first_color
        self.first_move = first_move
        self.colors = palette(light)
        maximum = max(1, max(value for value in samples if value is not None))
        magnitude = 10 ** math.floor(math.log10(maximum))
        self.ceiling = math.ceil(maximum / magnitude * 2) * magnitude / 2
        self.hovered = None
        self.setMinimumHeight(180)
        self.setMouseTracking(True)
        self.setAccessibleName("Seconds spent per move for White and Black")

    def _plot(self):
        return QRectF(self.rect()).adjusted(52, 18, -12, -32)

    def move_label(self, index):
        offset = index + (self.first_color == -1)
        return f"{self.first_move + offset // 2}{'...' if offset % 2 else '.'} {self.moves[index]}"

    def _bar(self, index):
        value = self.samples[index]
        if value is None:
            return QRectF()
        plot = self._plot()
        width = plot.width() / len(self.samples)
        height = max(2.0, plot.height() * value / self.ceiling)
        bar_width = max(1.0, min(18.0, width * 0.76))
        x = plot.left() + (index + 0.5) * width - bar_width / 2
        return QRectF(x, plot.bottom() - height, bar_width, height)

    def _hit(self, point):
        plot = self._plot()
        if not plot.contains(point):
            return None
        index = min(len(self.samples) - 1, int((point.x() - plot.left()) * len(self.samples) / plot.width()))
        return index if self._bar(index).contains(point) else None

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        plot = self._plot()
        font = QFont(self.font())
        font.setPixelSize(11)
        painter.setFont(font)
        for fraction in (0, 0.25, 0.5, 0.75, 1):
            y = plot.bottom() - fraction * plot.height()
            painter.setPen(QColor(self.colors["muted"]))
            painter.drawText(QRectF(0, y - 8, 43, 16),
                             Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                             f"{fraction * self.ceiling:.3g}")
            grid = QColor(self.colors["border"])
            grid.setAlpha(150)
            painter.setPen(QPen(grid, 1))
            painter.drawLine(QLineF(plot.left(), y, plot.right(), y))
        for index, value in enumerate(self.samples):
            if value is None:
                continue
            color = self.first_color if index % 2 == 0 else -self.first_color
            fill = QColor("#73b7e6" if color == 1 else "#dfaa57")
            if self.hovered is not None and self.hovered != index:
                fill.setAlpha(140)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(fill)
            painter.drawRoundedRect(self._bar(index), 2, 2)
        count = len(self.samples)
        for index in range(0, count, max(2, math.ceil(count / 10 / 2) * 2)):
            x = plot.left() + (index + 0.5) * plot.width() / count
            painter.setPen(QColor(self.colors["muted"]))
            painter.drawText(QRectF(x - 17, plot.bottom() + 6, 34, 18),
                             Qt.AlignmentFlag.AlignCenter, str(self.first_move + (index + (self.first_color == -1)) // 2))

    def mouseMoveEvent(self, event):
        index = self._hit(event.position())
        if index != self.hovered:
            self.hovered = index
            self.setCursor(Qt.CursorShape.PointingHandCursor if index is not None else Qt.CursorShape.ArrowCursor)
            if index is None:
                self.hover_ended.emit()
            else:
                self.move_hovered.emit(index)
            self.update()

    def leaveEvent(self, event):
        if self.hovered is not None:
            self.hovered = None
            self.hover_ended.emit()
            self.update()
        super().leaveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            index = self._hit(event.position())
            if index is not None:
                self.move_selected.emit(index)
                event.accept()
                return
        super().mouseReleaseEvent(event)
