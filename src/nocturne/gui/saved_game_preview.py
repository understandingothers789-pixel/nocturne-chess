"""Clickable move list for browsing a saved game's position preview."""

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtGui import QColor, QTextCursor
from PySide6.QtWidgets import QTextBrowser, QTextEdit

from ..core.variation import mainline
from .notation import html as notation_html
from .theme import palette
from .wheel import WheelSteps


class SavedGameMoves(QTextBrowser):
    """Select a mainline ply by clicking or scrolling; blank clicks return to the end."""

    position_selected = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setOpenLinks(False)
        self.setOpenExternalLinks(False)
        self.setFrameShape(QTextBrowser.Shape.NoFrame)
        self.setMouseTracking(True)
        self.viewport().setMouseTracking(True)
        self.viewport().installEventFilter(self)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._wheel_steps = WheelSteps()
        self._line = []
        self._move_cursors = {}
        self._game = None
        self._preview_board = None
        self._preview_ply = 0
        self._selected_ply = 0
        self._light = False
        self.anchorClicked.connect(self._activate_move)
        self.setAccessibleName("Saved game moves; click a move or use the mouse wheel to preview positions")

    @property
    def selected_ply(self):
        return self._selected_ply

    def set_game(self, game, light=False, *, at_cursor=False):
        self._game = game
        self._preview_board = None
        self._preview_ply = 0
        self._line = (game._line_nodes.copy() if at_cursor else mainline(game.nodes)) if game else []
        self._light = light
        self._wheel_steps.reset()
        self._move_cursors.clear()
        tokens = []
        if game:
            position = game.position_at_node(0)
            self._preview_board = position
            path = game._line_nodes[:game.cursor + 1]
            if self._line[:len(path)] == path:
                self._preview_board = game.board.copy()
                self._preview_ply = game.cursor
            first_halfmove = 2 * position.fullmove + (position.turn < 0)
            for halfmove, node_id in enumerate(self._line[1:], first_halfmove):
                prefix = f"{halfmove // 2}{'...' if halfmove % 2 else '.'} "
                tokens.append(prefix + notation_html(game.nodes[node_id].san, size=15))
        self._render(tokens)
        self.select_ply(game.cursor if game and at_cursor else len(self._line) - 1, emit=False)

    def select_ply(self, ply, *, emit=True):
        if not self._line:
            self._selected_ply = 0
            return
        self._selected_ply = max(0, min(len(self._line) - 1, ply))
        cursor = self._move_cursors.get(self._selected_ply)
        selections = []
        if cursor is not None:
            colors = palette(self._light)
            selection = QTextEdit.ExtraSelection()
            selection.cursor = cursor
            selection.format.setBackground(QColor(colors["selection"]))
            selection.format.setForeground(QColor(colors["selected_text"]))
            selections.append(selection)
        self.setExtraSelections(selections)
        if emit:
            self.position_selected.emit(self._selected_ply)

    def preview_position(self):
        """Move the preview board along the chosen line without changing the game."""
        ply = self._selected_ply
        board = self._preview_board
        if ply < self._preview_ply - ply:
            board = self._preview_board = self._game.position_at_node(0)
            self._preview_ply = 0
        for _ in range(self._preview_ply - ply):
            board.pop()
        for node_id in self._line[self._preview_ply + 1:ply + 1]:
            board.push(self._game.nodes[node_id].move)
        self._preview_ply = ply
        return board, self._game.nodes[self._line[ply]]

    def _activate_move(self, url):
        text = url.toString()
        if text.startswith("ply:") and text[4:].isdigit():
            self.select_ply(int(text[4:]))

    def _render(self, tokens):
        if not self._line:
            self.clear()
            return
        scroll = self.verticalScrollBar().value()
        colors = palette(self._light)
        style = f"color:{colors['history']}; text-decoration:none;"
        links = [f'<a href="ply:{ply}" style="{style}">{token}</a>' for ply, token in enumerate(tokens, 1)]
        body = " ".join(links) if links else '<span style="color:%s;">No moves in this game.</span>' % colors["muted"]
        self.setHtml(f'<div style="font-family:Consolas,monospace; font-size:14px; line-height:150%; '
                     f'white-space:pre-wrap;">{body}</div>')
        document = self.document()
        block = document.begin()
        while block.isValid():
            iterator = block.begin()
            while not iterator.atEnd():
                fragment = iterator.fragment()
                href = fragment.charFormat().anchorHref()
                if href.startswith("ply:"):
                    ply = int(href[4:])
                    cursor = self._move_cursors.get(ply)
                    if cursor is None:
                        cursor = QTextCursor(document)
                        cursor.setPosition(fragment.position())
                        self._move_cursors[ply] = cursor
                    cursor.setPosition(fragment.position() + fragment.length(), QTextCursor.MoveMode.KeepAnchor)
                iterator += 1
            block = block.next()
        self.verticalScrollBar().setValue(scroll)

    def wheelEvent(self, event):
        if self._step_wheel(event):
            return
        super().wheelEvent(event)

    def _step_wheel(self, event):
        steps = self._wheel_steps.consume(event)
        if steps is None:
            return False
        event.accept()
        if steps and self._line:
            self.select_ply(self._selected_ply + steps)
        return True

    def eventFilter(self, watched, event):
        if watched is self.viewport() and event.type() == QEvent.Type.Wheel:
            if self._step_wheel(event):
                return True
        return super().eventFilter(watched, event)

    def mousePressEvent(self, event):
        is_blank = (event.button() == Qt.MouseButton.LeftButton
                    and not self.anchorAt(event.position().toPoint()))
        super().mousePressEvent(event)
        if is_blank:
            self.select_ply(len(self._line) - 1)
