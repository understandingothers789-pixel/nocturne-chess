"""Desktop external-engine controller. No custom engine is used by the GUI."""

from collections import OrderedDict

from PySide6.QtCore import QObject, QTimer, Signal

from ..snapshots import milestones
from .uci_connection import UciConnection


class EngineController(QObject):
    message = Signal(int, str, object)
    discovered = Signal(object)
    status = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.generation = 0
        self.connection = UciConnection(self)
        self.connection.information.connect(self._info)
        self.connection.observation.connect(self._observe)
        self.connection.completed.connect(self._result)
        self.connection.failed.connect(self._error)
        self.connection.discovered.connect(self.discovered)
        self.connection.status.connect(self.status)
        self._busy = False
        self.board = None
        self.lines = {}
        self.exact_lines = {}
        self._snapshot_lines = {}
        self._snapshot_nodes = 0
        self._snapshot_pending = []
        self._snapshot_required = 1
        self._managed_limits = None
        self._limit_reached = False
        self._pv_stop_sent = False
        self._validated_pvs = OrderedDict()
        self.startup_output_timeout = 3
        self._startup_watch = QTimer(self)
        self._startup_watch.setInterval(3000)
        self._startup_watch.timeout.connect(self._check_startup)
        self._startup_request = None
        self._startup_retries = 0
        self.history_capture = False
        self.snapshot_capture = False

    @property
    def busy(self):
        return self._busy

    def set_snapshot_capture(self, enabled):
        if self.snapshot_capture == bool(enabled):
            return
        self.snapshot_capture = bool(enabled)
        self.connection.observe_nodes = self.snapshot_capture or self.history_capture
        self._snapshot_pending = []
        self._snapshot_lines = {rank: dict(info) for rank, info in self.lines.items()}
        self._snapshot_nodes = max((info.get("nodes", 0) for info in self.lines.values()), default=0)

    def set_history_capture(self, enabled):
        self.history_capture = bool(enabled)
        self.connection.observe_nodes = self.snapshot_capture or self.history_capture

    def connect_engine(self, path, arguments=None):
        self.stop()
        self.connection.launch(path, arguments)

    def start(
        self,
        game,
        limits,
        external="",
        kind="search",
        tablebase_path="",
        options=None,
        infinite=False,
        multipv=1,
        searchmoves=None,
        arguments=None,
        nodes_only=False,
        ensure_pv_length=False,
        time_enabled=True,
        time_nodes_only=False,
        adaptive_hash=False,
        search_context=None,
    ):
        if not external:
            raise ValueError("Select your Stockfish or another UCI executable first")
        self.stop()
        self.board = game.board.copy()
        self._validated_pvs.clear()
        self.lines = {}
        self.exact_lines = {}
        self._snapshot_lines = {}
        self._snapshot_nodes = 0
        self._snapshot_pending = []
        legal_count = sum(1 for _ in self.board.legal_moves())
        self._snapshot_required = min(multipv, len(searchmoves) if searchmoves else legal_count)
        desired = dict(options or {})
        desired["MultiPV"] = multipv
        desired["UCI_AnalyseMode"] = kind == "analysis" or infinite
        if tablebase_path:
            desired["SyzygyPath"] = tablebase_path
        desired["UCI_Chess960"] = bool(getattr(self.board, "chess960", False))
        if (not self.connection.matches_engine(external, arguments) or not self.connection.alive
                or self.connection.phase in ("failed", "closed")):
            self.connection.launch(external, arguments)
        position = "position fen " + game.initial_fen
        if game.cursor:
            position += " moves " + " ".join(m.uci() for m in game.moves[: game.cursor])
        if infinite:
            go = "go infinite"
        elif nodes_only and limits.nodes:
            go = f"go nodes {limits.nodes}"
        else:
            go = "go" if time_nodes_only else f"go depth {limits.depth}"
            if time_enabled:
                go += f" movetime {max(1, int(limits.seconds * 1000))}"
        if limits.nodes and not nodes_only and not infinite:
            go += " nodes " + str(limits.nodes)
        if searchmoves:
            valid = [self.board.parse_uci(m).uci() for m in searchmoves]
            go += " searchmoves " + " ".join(valid)
        if ensure_pv_length and not infinite:
            # A single uninterrupted search. The GUI owns the stopping condition;
            # passing UCI limits here would let the engine stop prematurely.
            self._managed_limits = (limits.nodes or 0,
                                    0 if nodes_only else limits.depth,
                                    0 if nodes_only or not time_enabled else limits.seconds)
            go = "go infinite"
            if searchmoves:
                go += " searchmoves " + " ".join(valid)
        self._busy = True
        self._startup_retries = 0
        study = game.id if search_context is None else (game.id, search_context)
        self._startup_request = (external, list(arguments or []), position, go, desired, study, adaptive_hash) if kind == "analysis" else None
        self.connection.request(self.generation, position, go, desired, study, adaptive_hash=adaptive_hash)
        if self._startup_request:
            self._startup_watch.start()
        return self.generation

    def _validated_info(self, info):
        # Legal moves and SAN depend on the position, not the move counters.
        key = (self.board.key, self.board.chess960, tuple(info["pv"][:128]))
        cached = self._validated_pvs.get(key)
        if cached is None:
            # PV formatting needs legal moves and SAN, not drawing arrays or
            # position hashes. Use the same rules board without rebuilding the
            # GUI wrapper after every ply of every new engine variation.
            position = self.board.native.copy(stack=False)
            pv, texts = [], []
            for text in key[2]:
                try:
                    move = position.parse_uci(text)
                    if not move:  # UCI null moves are not legal PV moves.
                        break
                    texts.append(position.san_and_push(move))
                    pv.append(text)
                except ValueError:
                    break
            if not pv:
                return None
            cached = (tuple(pv), tuple(texts))
            self._validated_pvs[key] = cached
            if len(self._validated_pvs) > 64:
                self._validated_pvs.popitem(last=False)
        else:
            self._validated_pvs.move_to_end(key)
        pv, texts = list(cached[0]), list(cached[1])
        return dict(
            info, pv=pv, san=texts, engine=self.connection.name,
            applied_options={k: v for k, v in self.connection.confirmed.items() if k != "__study"},
        )

    def _observe(self, generation, info):
        if not self.snapshot_capture:
            return
        if generation != self.generation or not self._busy:
            return
        self._snapshot_lines[info["multipv"]] = dict(info)
        nodes = info.get("nodes", 0)
        self._snapshot_pending.extend(milestones(self._snapshot_nodes, nodes))
        self._snapshot_nodes = max(self._snapshot_nodes, nodes)
        if len(self._snapshot_lines) >= self._snapshot_required:
            self._flush_snapshot()

    def _flush_snapshot(self):
        if not self._snapshot_pending:
            return
        lines = [self._validated_info(self._snapshot_lines[rank]) for rank in sorted(self._snapshot_lines)]
        lines = [line for line in lines if line]
        if lines:
            targets, self._snapshot_pending = self._snapshot_pending, []
            self.message.emit(self.generation, "snapshot", {
                "milestones": targets, "observed_nodes": self._snapshot_nodes, "lines": lines,
            })

    def _info(self, generation, info):
        if generation != self.generation or not self._busy or self._pv_stop_sent:
            return
        info = self._validated_info(info)
        if info is None:
            return
        self._startup_watch.stop()
        self._startup_request = None
        self.lines[info["multipv"]] = info
        if info.get("bound", "exact") == "exact":
            self.exact_lines[info["multipv"]] = info.copy()
        self.message.emit(generation, "info", info)
        if generation != self.generation or not self._busy or self.connection.phase == "finishing":
            return
        if self._managed_limits:
            nodes, depth, seconds = self._managed_limits
            self._limit_reached |= bool(
                (nodes and info.get("nodes", 0) >= nodes)
                or (depth and info.get("depth", 0) >= depth)
                or (seconds and info.get("seconds", 0) >= seconds)
            )
        if (self._limit_reached and not self._pv_stop_sent
                and info["multipv"] == self._snapshot_required and self._pvs_complete()):
            self._pv_stop_sent = True
            # Retain the active generation so bestmove completes normally.
            self.connection.send("stop")

    def _pvs_complete(self):
        for rank in range(1, self._snapshot_required + 1):
            pv = self.lines.get(rank, {}).get("pv", [])
            if len(pv) >= 3:
                continue
            position = self.board.native.copy(stack=True)
            for text in pv:
                position.push(position.parse_uci(text))
            if not pv or not position.is_game_over(claim_draw=True):
                return False
        return True

    def _result(self, generation, bestmove):
        if generation != self.generation or not self._busy:
            return
        self._startup_watch.stop()
        self._startup_request = None
        self._flush_snapshot()
        if generation != self.generation or not self._busy:
            return
        self._busy = False
        try:
            if bestmove == "0000" and any(self.board.legal_moves()):
                raise ValueError("No move in a nonterminal position")
            move = self.board.parse_uci(bestmove).uci() if bestmove != "0000" else None
        except ValueError:
            self._error("Engine returned an illegal or outdated move: " + bestmove)
            return
        self.message.emit(
            generation, "result", {
                "move": move,
                "info": self.lines.get(1, {}),
                "lines": {rank: info.copy() for rank, info in self.lines.items()},
                "exact_lines": {rank: info.copy() for rank, info in self.exact_lines.items()},
                "stopped": False,
            }
        )

    def _check_startup(self):
        if not self._busy or not self._startup_request:
            self._startup_watch.stop()
            return
        if self.connection.phase == "search" and not getattr(self.connection, "_first_output", False):
            # Count from dispatch, not from the earlier handshake or hash setup.
            import time
            if time.perf_counter() - self.connection._search_started >= self.startup_output_timeout:
                self._retry_startup(f"No engine output after {self.startup_output_timeout} seconds")

    def _retry_startup(self, reason):
        if not self._busy or not self._startup_request:
            return False
        if self._startup_retries >= 3:
            self._startup_watch.stop()
            self._startup_request = None
            self.connection.close()
            self._busy = False
            self.message.emit(self.generation, "error", {"message": reason + "; retries exhausted. Open Engine diagnostics."})
            return True
        self._startup_retries += 1
        external, arguments, position, go, desired, study, adaptive_hash = self._startup_request
        self.connection.log.append(f"Startup recovery {self._startup_retries}/3: {reason}")
        self.status.emit(f"Engine not responding · retrying ({self._startup_retries}/3)…")
        try:
            self.connection.launch(external, arguments)
            self.connection.request(self.generation, position, go, desired, study, adaptive_hash=adaptive_hash)
        except (OSError, RuntimeError, ValueError) as exc:
            self._startup_watch.stop()
            self._startup_request = None
            self._busy = False
            self.message.emit(self.generation, "error", {"message": str(exc)})
            return True
        self._startup_watch.start()
        return True

    def _error(self, message):
        if "did not respond during" in message and self._retry_startup(message):
            return
        self._startup_watch.stop()
        self._startup_request = None
        self._busy = False
        self.message.emit(self.generation, "error", {"message": message})

    def stop(self):
        self._startup_watch.stop()
        self._startup_request = None
        if self._busy and self.connection.observe_nodes:
            self._flush_snapshot()
        self._managed_limits = None
        self._limit_reached = False
        self._pv_stop_sent = False
        self.generation += 1
        self._busy = False
        self.lines = {}
        self.exact_lines = {}
        self.connection.stop()

    def close(self):
        self.stop()
        self.connection.close()
