"""Keep hover help outside the visible move text and cursor preview."""

from PySide6.QtCore import QEvent, QObject, QPoint, QRect, Qt, QTimer
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QApplication, QAbstractItemView, QLabel, QMenu, QTabBar, QToolTip, QWidget

from .moves import MoveText
from .theme import palette


def free_tooltip_rect(anchor, size, bounds, blocked):
    """Pick the closest fitting rectangle from the edges of the occupied areas."""
    width, height = size.width(), size.height()
    right = bounds.right() - width + 1
    bottom = bounds.bottom() - height + 1
    if right < bounds.left() or bottom < bounds.top():
        return QRect()
    x = [anchor.x(), anchor.x() - width - 12, bounds.left(), right]
    y = [anchor.y() + 16, anchor.y() - height - 8, bounds.top(), bottom]
    occupied = [rect.adjusted(-4, -4, 4, 4) for rect in blocked] + [QRect(anchor, anchor).adjusted(-3, -3, 3, 3)]
    for rect in occupied:
        x.extend((rect.left() - width, rect.right() + 1))
        y.extend((rect.top() - height, rect.bottom() + 1))
    x = set(max(bounds.left(), min(n, right)) for n in x)
    y = set(max(bounds.top(), min(n, bottom)) for n in y)
    choices = sorted((abs(a - anchor.x()) + abs(b - anchor.y() - 16), b, a) for a in x for b in y)
    for _, b, a in choices:
        rect = QRect(a, b, width, height)
        if not any(rect.intersects(obstacle) for obstacle in occupied):
            return rect
    return QRect()


def visible_rect(widget):
    region = widget.visibleRegion().boundingRect()
    return region.translated(widget.mapToGlobal(QPoint())) if widget.isVisible() else QRect()


def _workspace_tooltips(widget):
    while widget is not None:
        if tooltips := getattr(widget, "variation_tooltips", None):
            return tooltips
        widget = widget.parentWidget()
    return None


class VariationTooltips(QObject):
    def __init__(self, window):
        super().__init__(window)
        self.window = window
        self.source = None
        self.bubble = QLabel(window, Qt.WindowType.ToolTip | Qt.WindowType.WindowTransparentForInput
                             | Qt.WindowType.WindowDoesNotAcceptFocus)
        self.bubble.setObjectName("variationTooltip")
        self.bubble.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.bubble.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.bubble.setMargin(8)
        self.bubble.setWordWrap(True)
        self.light = None
        self.timer = QTimer(self, singleShot=True)
        self.timer.timeout.connect(self.hide)
        QApplication.instance().installEventFilter(self)

    def protected_rects(self):
        views = self.window.findChildren(MoveText)
        rects = [visible_rect(view.viewport()) for view in views
                 if view.has_moves() and (view.candidate_rank is not None or view.compact) and view.isVisible()]
        preview = self.window.hover_preview
        if preview.isVisible():
            rects.append(visible_rect(preview))
        return [rect for rect in rects if not rect.isEmpty()]

    def hide(self):
        self.source = None
        self.bubble.hide()

    def show(self, source, point, tip, blocked=None):
        if not tip:
            self.hide()
            QToolTip.hideText()
            return
        if blocked is None:
            blocked = self.protected_rects()
        QToolTip.hideText()
        screen = QGuiApplication.screenAt(point) or source.screen()
        light = self.window.config.get("light", False)
        if self.light != light:
            self.light = light
            colors = palette(light)
            self.bubble.setStyleSheet(f'QLabel#variationTooltip {{background: {colors["raised"]}; '
                                      f'color: {colors["text"]}; border: 1px solid {colors["border"]}; '
                                      'border-radius: 5px;}')
        self.bubble.setText(tip)
        # Limit width before wrapping, including the frame and contents margins.
        width = min(300, max(45, self.bubble.sizeHint().width()))
        self.bubble.resize(width, max(26, self.bubble.heightForWidth(width)))
        rect = free_tooltip_rect(point, self.bubble.size(), screen.availableGeometry().adjusted(5, 5, -5, -5), blocked)
        if rect.isEmpty():
            self.hide()
            return
        self.source = source
        self.bubble.move(rect.topLeft())
        self.bubble.show()
        self.timer.start(source.toolTipDuration() if source.toolTipDuration() > 0 else 7000)

    def _tip_at(self, widget, point):
        parent = widget.parentWidget()
        if isinstance(parent, MoveText) and widget is parent.viewport():
            tip = parent.depth_tooltip(point)
            if tip:
                return tip
        if isinstance(widget, QMenu):
            if widget.toolTipsVisible() and (action := widget.actionAt(point)):
                return action.toolTip()
        if isinstance(widget, QTabBar):
            index = widget.tabAt(point)
            if index >= 0 and widget.tabToolTip(index):
                return widget.tabToolTip(index)
        if isinstance(parent, QAbstractItemView) and widget is parent.viewport():
            tip = parent.indexAt(point).data(Qt.ItemDataRole.ToolTipRole)
            if tip:
                return str(tip)
        return widget.toolTip()

    def eventFilter(self, widget, event):
        kind = event.type()
        if self.source is not None and (
            kind in (QEvent.Type.MouseButtonPress, QEvent.Type.KeyPress, QEvent.Type.Wheel, QEvent.Type.WindowDeactivate)
            or (kind in (QEvent.Type.Leave, QEvent.Type.Hide) and widget is self.source)
            or (kind in (QEvent.Type.Move, QEvent.Type.Resize, QEvent.Type.Show)
                and (widget in (self.window, self.window.hover_preview) or isinstance(widget, MoveText)))
        ):
            self.hide()
        if kind == QEvent.Type.Paint and self.source is not None and isinstance(widget, QWidget):
            view = widget.parentWidget()
            if (isinstance(view, MoveText) and (view.candidate_rank is not None or view.compact)
                    and widget is view.viewport() and view.has_moves()
                    and self.bubble.geometry().intersects(visible_rect(widget))):
                self.hide()
        if (kind != QEvent.Type.ToolTip or not isinstance(widget, QWidget)
                or _workspace_tooltips(widget) is not self
                or (isinstance(widget, QMenu) and self.window._is_top_menu(widget))):
            return False
        # Dialogs have their own help and can intentionally cover the workspace.
        if widget.window() is not self.window and not isinstance(widget.window(), QMenu):
            return False
        if tip := self._tip_at(widget, event.pos()):
            occupied = [*self.protected_rects(), widget.geometry()] if isinstance(widget, QMenu) else None
            self.show(widget, event.globalPos(), tip, occupied)
            return True
        self.hide()
        return False


def show_workspace_tooltip(source, point, tip):
    tooltips = _workspace_tooltips(source)
    if tooltips is not None:
        tooltips.show(source, point, tip)
    elif not tip:
        QToolTip.hideText()
    else:
        QToolTip.showText(point, tip, source)
