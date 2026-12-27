"""Cancellable, source-specific coverage with durable departure markers."""

from dataclasses import replace
import time

from PySide6.QtCore import QObject, QTimer, Signal

from ..core.rules import Board, native
from ..explorer import CACHE_AGE, RATINGS, SPEEDS, ExplorerCache, ExplorerQuery, rating_groups, valid_explorer_month
from .explorer_client import ExplorerClient


class OpeningCoverage(QObject):
    changed = Signal()

    def __init__(self, cache_path, parent=None):
        super().__init__(parent)
        self.client = ExplorerClient(ExplorerCache(cache_path), self, interval_ms=1500)
        self.client.result.connect(self._result)
        self.client.status.connect(self._status)
        self.context = None
        self.message = ""
        self.departure = None
        self.running = False
        self._generation = 0

    @staticmethod
    def signature(game, source, speed, rating, *, since="", until="", groups=()):
        speed, rating = (speed, rating) if source == "lichess" else ("all", 0)
        path = tuple((node, game.nodes[node].move.uci() if game.nodes[node].move else "")
                     for node in game._line_nodes)
        return (game.id, game.initial_fen, path, source, speed, rating, since if source != "chessdb" else "",
                until if source != "chessdb" else "", rating_groups(groups) if source == "lichess" else ())

    @staticmethod
    def _records(game):
        records = game.metadata.get("database_coverage", [])
        if not isinstance(records, list):
            return []
        now = time.time()
        valid = [r for r in records[-64:] if isinstance(r, dict)
                and r.get("source") in ("masters", "lichess", "chessdb")
                and r.get("initial_fen") == game.initial_fen
                and r.get("speed") in ("all", *SPEEDS)
                and type(r.get("rating")) is int and r["rating"] in RATINGS
                and isinstance(r.get("line"), list) and len(r["line"]) <= 20000
                and all(isinstance(move, str) and len(move) <= 5 for move in r["line"])
                and "departure" in r and (r["departure"] is None or type(r["departure"]) is int
                     and 0 <= r["departure"] <= len(r["line"]))
                and isinstance(r.get("message"), str) and len(r["message"]) <= 1000
                and type(r.get("stamp")) in (int, float) and 0 <= now - r["stamp"] < CACHE_AGE]
        result = []
        for record in valid:
            since, until = record.get("since", ""), record.get("until", "")
            if not valid_explorer_month(since) or not valid_explorer_month(until) or (since and until and since > until):
                continue
            try:
                groups = rating_groups(record.get("groups", ()))
            except ValueError:
                continue
            result.append(dict(record, since=since, until=until, groups=list(groups)))
        return result

    @classmethod
    def markers(cls, game, *, allow_lichess=True, speed="all", rating=0, since="", until="", groups=()):
        """Resolve saved UCI paths anew, so editing/reindexing cannot move a marker."""
        markers = {}
        for record in cls._records(game):
            source, ply = record["source"], record["departure"]
            if not ply or (source != "chessdb" and not allow_lichess):
                continue
            if source != "chessdb" and (record["since"], record["until"]) != (since, until):
                continue
            if source == "lichess" and (record["speed"], record["rating"], tuple(record["groups"])) != (speed, rating, groups):
                continue
            node = 0
            for uci in record["line"][:ply]:
                node = next((child for child in game.nodes[node].children
                             if game.nodes[child].move.uci() == uci), None)
                if node is None:
                    break
            if node is None:
                continue
            query = ExplorerQuery(game.initial_fen, source, record["speed"], record["rating"], since, until, groups)
            label = cls._label(query)
            text = (f"{label}: first position with no stored cloud analysis (unknown)"
                    if source == "chessdb" else f"{label}: first position with no games found")
            markers.setdefault(node, set()).add(text)
        return {node: "\n".join(sorted(labels)) for node, labels in markers.items()}

    @staticmethod
    def _label(query):
        if query.source == "chessdb":
            return "ChessDB Cloud Analysis"
        filters = [query.speed if query.speed != "all" else "all speeds", query.rating_label] if query.source == "lichess" else []
        if query.date_label:
            filters.append(query.date_label)
        return query.label + (" (" + ", ".join(filters) + ")" if filters else "")

    def start(self, game, source="masters", speed="all", rating=0, token="", *, force=False, since="", until="", groups=()):
        self.cancel()
        self.context = self.signature(game, source, speed, rating, since=since, until=until, groups=groups)
        self.game = game
        self.items = []
        board = Board(game.initial_fen)
        if board.chess960:
            self.message = "Opening coverage is available for standard chess."
            self.changed.emit()
            return
        query = ExplorerQuery(board.fen(), source, speed, rating, since, until, groups)
        self.source_label = self._label(query)
        self.record_key = dict(source=source, speed=speed if source == "lichess" else "all",
                               rating=rating if source == "lichess" else 0, initial_fen=game.initial_fen,
                               since=query.since, until=query.until, groups=list(query.groups),
                               line=[game.nodes[node].move.uci() for node in game._line_nodes[1:]])
        self.client.set_lichess_token(token)
        self.index = 0
        self.previous_count = None
        self.departure = None
        if not force:
            for record in reversed(self._records(game)):
                if all(record[k] == value for k, value in self.record_key.items()):
                    ply = record["departure"]
                    self.departure = game._line_nodes[ply] if ply is not None else None
                    self.message = record["message"]
                    self.changed.emit()
                    return
        self.items.append((0, query))
        # Snapshot the branch, but only build queries until the first departure.
        self._position = board.native
        self._steps = [(i, native(game.nodes[i].move)) for i in game._line_nodes[1:]]
        self.running = True
        self._next()

    def _remember(self):
        records = [record for record in self._records(self.game)
                   if any(record[k] != value for k, value in self.record_key.items())]
        ply = next((i for i, (node, _) in enumerate(self.items) if node == self.departure), None)
        records.append(dict(self.record_key, departure=ply, message=self.message, stamp=time.time()))
        self.game.metadata["database_coverage"] = records[-64:]

    def cancel(self, clear=True):
        self._generation += 1
        self.running = False
        self.client.cancel()
        if clear:
            self.context = None
            self.departure = None
            self.message = ""
        else:
            self.message = "Database scan stopped · coverage incomplete"
        self.changed.emit()

    def _next(self):
        if not self.running:
            return
        if self.index == len(self.items):
            self.running = False
            detail = ("Every position has stored cloud analysis" if self.record_key["source"] == "chessdb"
                      else f"Every position found · final position: {self.previous_count:,} games")
            self.message = f"{self.source_label} · {detail}"
            self._remember()
            self.changed.emit()
            return
        self.message = f"Checking database coverage · position {self.index + 1}/{len(self._steps) + 1}"
        self.changed.emit()
        self.client.load(self.items[self.index][1], allow_stale=False)

    def _result(self, key, data, origin):
        if not self.running or self.index >= len(self.items) or key != self.items[self.index][1].key:
            return
        cloud = self.record_key["source"] == "chessdb"
        count = data.get("total")
        if (cloud and data.get("status") == "unknown") or (not cloud and count == 0):
            self.running = False
            self.departure = self.items[self.index][0]
            detail = ("No stored cloud analysis" if cloud else
                      f"0 games · previous position: {self.previous_count:,} games"
                      if self.previous_count is not None else "0 games at the starting position")
            self.message = f"{self.source_label} · {detail}"
            self._remember()
            self.changed.emit()
            return
        self.previous_count = count
        if self.index < len(self._steps):
            node, move = self._steps[self.index]
            self._position.push(move)
            self.items.append((node, replace(self.items[0][1], fen=self._position.fen())))
        self.index += 1
        generation = self._generation
        QTimer.singleShot(0, lambda: self._next() if generation == self._generation else None)

    def _status(self, key, message):
        if not self.running or self.index >= len(self.items) or key != self.items[self.index][1].key:
            return
        if message.startswith(("Loading ", "Cached ·", "Live ·")):
            return
        self.running = False
        self.message = message + " · coverage incomplete"
        self.changed.emit()

    def close(self):
        self.cancel()
        self.client.close()
