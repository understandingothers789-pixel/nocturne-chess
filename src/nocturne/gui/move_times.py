"""Elapsed time for the selected game line."""

from PySide6.QtCore import QLineF, QRectF, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QLabel, QToolTip, QVBoxLayout, QWidget

from .theme import palette


def show_move_times(game, light, parent):
    dialog = QDialog(parent)
    dialog.setWindowTitle("Move time graph")
    dialog.resize(640, 330)
    layout = QVBoxLayout(dialog)
    samples = [game.move_time(ply) for ply in range(1, len(game.moves) + 1)]
    if any(value is not None for value in samples):
        first_color = game.board.turn if game.cursor % 2 == 0 else -game.board.turn
        layout.addWidget(QLabel("White in blue · Black in orange · Gaps indicate missing times"))
        layout.addWidget(MoveTimeGraph(samples, game.sans, first_color, light), 1)
        layout.addWidget(QLabel("Seconds per move, from the start of the selected line"))
    else:
        layout.addWidget(QLabel("No move times are available for this line."), 1)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
    buttons.rejected.connect(dialog.reject)
    layout.addWidget(buttons)
    dialog.exec()
    dialog.deleteLater()


class MoveTimeGraph(QWidget):
    def __init__(self, samples, moves, first_color, light):
        super().__init__()
        self.samples = samples
        self.moves = moves
        self.first_color = first_color
        self.colors = palette(light)
        self.ceiling = max(1, max(value for value in samples if value is not None))
        self.setMinimumHeight(180)
        self.setMouseTracking(True)
        self.setAccessibleName("Seconds spent per move for White and Black")

    def _plot(self):
        return QRectF(self.rect()).adjusted(65, 10, -12, -20)

    def paintEvent(self, event):
        painter = QPainter(self)
        plot = self._plot()
        for fraction in (0, 0.5, 1):
            y = plot.bottom() - fraction * plot.height()
            painter.setPen(QColor(self.colors["muted"]))
            painter.drawText(QRectF(0, y - 8, 59, 16), Qt.AlignmentFlag.AlignRight, f"{fraction * self.ceiling:.3g} s")
            painter.setPen(QColor(self.colors["border"]))
            painter.drawLine(QLineF(plot.left(), y, plot.right(), y))
        width = plot.width() / len(self.samples)
        for index, value in enumerate(self.samples):
            if value is None:
                continue
            color = self.first_color if index % 2 == 0 else -self.first_color
            height = max(1, plot.height() * value / self.ceiling)
            bar_width = max(1, min(18, width * 0.8))
            x = plot.left() + (index + 0.5) * width - bar_width / 2
            painter.fillRect(QRectF(x, plot.bottom() - height, bar_width, height),
                             QColor("#4f91db" if color == 1 else "#d88934"))

    def mouseMoveEvent(self, event):
        plot = self._plot()
        point = event.position()
        if plot.contains(point):
            index = min(len(self.samples) - 1, int((point.x() - plot.left()) * len(self.samples) / plot.width()))
            value = self.samples[index]
            if value is not None:
                QToolTip.showText(event.globalPosition().toPoint(), f"{self.moves[index]} · {value:.1f} s", self)
                return
        QToolTip.hideText()
