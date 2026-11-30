"""Asynchronous local policy requests with stale-position rejection and cache."""

from collections import OrderedDict
import hashlib
import json
from pathlib import Path
import sys

from PySide6.QtCore import QObject, QProcess, QProcessEnvironment, QTimer, Signal
from . import RATINGS, MODEL_REVISION


def ready_gpu_runtime(runtime):
    if not (runtime / "Scripts/python.exe").is_file():
        return False
    try:
        marker = json.loads((runtime / "ready.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    if not isinstance(marker, dict):
        return False
    device = marker.get("device")
    return (isinstance(device, str) and marker.get("gpu") is True
            and device.startswith(("NVIDIA CUDA · ", "DirectML · ")))


class MaiaController(QObject):
    changed = Signal(dict)
    status = Signal(str)
    device_changed = Signal(str)

    def __init__(self, directory, parent=None):
        super().__init__(parent)
        self.prefetch_queue = []
        self._prefetch_iter = iter(())
        self._prefetch_active = None
        self._prefetch_id = 0
        self.foreground_busy = lambda: False
        self.prefetch_timer = QTimer(self)
        self.prefetch_timer.setInterval(500)
        self.prefetch_timer.timeout.connect(self._prefetch_next)
        self.prefetch_timer.start()
        self.device_mode = "auto"
        self.gpu_setup_active = False
        self.device_label = "not loaded"
        self._external = False
        self._cpu_retry = False
        self.directory = Path(directory)
        self.process = QProcess(self)
        self.process.readyReadStandardOutput.connect(self._read)
        self.process.readyReadStandardError.connect(lambda: self.process.readAllStandardError())
        self.process.errorOccurred.connect(self._error)
        self.process.finished.connect(self._finished)
        self._buffer = b""
        self._serial = 0
        self._active = None
        self._queued = None
        self._ready = False
        self._busy = False
        self._failed = False
        self._closing = False
        self.ratings = getattr(self, "ratings", RATINGS)
        self.outcomes = {}
        self.policies = {}
        self.cache = OrderedDict()
        self.value_cache = {}
        self.cache_path = self.directory / "maia-policy-cache.json"
        self.cache_timer = QTimer(self)
        self.cache_timer.setSingleShot(True)
        self.cache_timer.setInterval(5000)
        self.cache_timer.timeout.connect(self._flush_background_cache)
        try:
            data = json.loads(self.cache_path.read_text())
            if data.get("model") == MODEL_REVISION:
                positions, outcomes = data.get("positions", {}), data.get("outcomes", {})
                if isinstance(positions, dict) and isinstance(outcomes, dict):
                    self.cache.update((k, v) for k, v in list(positions.items())[-128:] if isinstance(v, dict))
                    self.value_cache = {k: v for k, v in outcomes.items() if k in self.cache and isinstance(v, dict)}
        except (OSError, ValueError, AttributeError):
            pass
        self.debounce = QTimer(self)
        self.debounce.setSingleShot(True)
        self.debounce.setInterval(100)
        self.debounce.timeout.connect(self._dispatch)

    def set_rating_range(self, minimum, maximum):
        if type(minimum) is not int or type(maximum) is not int or minimum not in RATINGS or maximum not in RATINGS or minimum >= maximum:
            raise ValueError("Choose an increasing Maia range between 600 and 3000")
        ratings = tuple(r for r in RATINGS if minimum <= r <= maximum)
        if ratings != self.ratings:
            self.stop()  # Cancel old foreground batches and prefetch work.
            self.ratings = ratings

    @staticmethod
    def position_key(root, moves):
        return hashlib.sha256(json.dumps([MODEL_REVISION, "white-wdl-v1", root, moves], separators=(",", ":")).encode()).hexdigest()

    def prefetch(self, root, histories, rating):
        if rating not in self.ratings:
            raise ValueError("Selected Maia rating is outside the configured range")
        self.prefetch_queue = []
        self._prefetch_iter = ((root, moves, rating) for moves in histories)

    def _prefetch_next(self):
        gpu = self.device_label.startswith(("NVIDIA CUDA", "AMD ROCm", "DirectML"))
        if (not gpu or self.device_mode != "auto" or self._closing or self._failed
                or not self._ready or self._busy or self._queued or self.debounce.isActive()
                or self.foreground_busy()):
            return
        # Bound each timer tick even when a long variation is already cached.
        for _ in range(8):
            if not self.prefetch_queue:
                task = next(self._prefetch_iter, None)
                if task is None:
                    return
                self.prefetch_queue.append(task)
            root, moves, rating = self.prefetch_queue.pop(0)
            key = self.position_key(root, moves)
            if all(str(r) in self.cache.get(key, {}) and str(r) in self.value_cache.get(key, {}) for r in self.ratings):
                continue
            self._prefetch_id -= 1
            self._prefetch_active = (self._prefetch_id, key)
            ratings = [r for r in [rating] + [r for r in self.ratings if r != rating]
                       if str(r) not in self.cache.get(key, {}) or str(r) not in self.value_cache.get(key, {})][:2]
            self.prefetch_queue.insert(0, (root, moves, rating))
            self._busy = True
            self.process.write((json.dumps({"id": self._prefetch_id, "root": root,
                                           "moves": moves, "ratings": ratings}) + "\n").encode())
            return

    def request(self, root, moves, rating=1800, sweep=False):
        self.prefetch_queue = []
        self._prefetch_iter = iter(())
        if rating not in self.ratings:
            raise ValueError("Selected Maia rating is outside the configured range")
        ratings = [rating] + ([r for r in self.ratings if r != rating] if sweep else [])
        key = self.position_key(root, moves)
        signature = (key, tuple(ratings))
        if self._queued and self._queued[0] == signature:
            return
        if (not self._queued and self._active and self._active[0] == signature
                and self._active[1]["id"] == self._serial
                and (self._busy or all(str(r) in self.cache.get(key, {})
                                       and str(r) in self.value_cache.get(key, {}) for r in ratings))):
            return
        self._serial += 1
        if key in self.cache:
            self.cache.move_to_end(key)
        self.outcomes = dict(self.value_cache.get(key, {}))
        self.policies = dict(self.cache.get(key, {}))
        self.changed.emit(self.policies)
        request = {"id": self._serial, "root": root, "moves": moves, "ratings": ratings}
        self._queued = (signature, request)
        if all(str(r) in self.policies and str(r) in self.outcomes for r in ratings):
            self._active, self._queued = self._queued, None
            self.status.emit("Maia-3 79M · cached")
            return
        self.status.emit("Maia-3 79M · calculating…")
        self.debounce.start()

    def _dispatch(self):
        if self._closing or not self._queued or self._failed:
            return
        if self.process.state() == QProcess.ProcessState.NotRunning:
            self._set_device("not loaded")
            if getattr(sys, "frozen", False):
                folder = Path(sys.executable).parent / "Maia"
                command = [str(folder / "NocturneMaia.exe"), str(folder / "maia3-79m.pt")]
            else:
                checkpoint = Path(__file__).resolve().parents[3] / "models" / "maia3-79m.pt"
                if not checkpoint.is_file():
                    self.status.emit("Maia-3 79M · model included in Windows download")
                    return
                command = [sys.executable, "-m", "nocturne.maia.worker", str(checkpoint)]
            runtime = self.directory / "maia-gpu"
            python = runtime / "Scripts/python.exe"
            self._external = (self.device_mode == "auto" and not self.gpu_setup_active and not self._cpu_retry
                              and ready_gpu_runtime(runtime))
            env = QProcessEnvironment.systemEnvironment()
            env.insert("NOCTURNE_MAIA_DEVICE", "cpu" if self._cpu_retry else self.device_mode)
            if self._external:
                source = (Path(sys.executable).parent / "Maia" / "gpu-source" if getattr(sys, "frozen", False)
                          else Path(__file__).resolve().parents[2])
                env.insert("PYTHONPATH", str(source))
                checkpoint = (Path(sys.executable).parent / "Maia" / "maia3-79m.pt" if getattr(sys, "frozen", False)
                              else Path(__file__).resolve().parents[3] / "models/maia3-79m.pt")
                command = [str(python), "-m", "nocturne.maia.worker", str(checkpoint)]
            self.process.setProcessEnvironment(env)
            self.status.emit("Loading Maia-3 79M…")
            self.process.start(command[0], command[1:])
            return
        if not self._ready or self._busy:
            return
        self._active, self._queued = self._queued, None
        self._busy = True
        self.process.write((json.dumps(self._active[1]) + "\n").encode())
        self.status.emit(f"Maia-3 79M · {self.device_label} · predicting…")

    def _read(self):
        self._buffer += bytes(self.process.readAllStandardOutput())
        while b"\n" in self._buffer:
            raw, self._buffer = self._buffer.split(b"\n", 1)
            try:
                message = json.loads(raw)
            except (ValueError, UnicodeError):
                continue
            if not isinstance(message, dict):
                continue
            background = self._prefetch_active
            if background and message.get("id") == background[0]:
                if message.get("device"):
                    self._set_device(message["device"])
                key = background[1]
                self.cache.setdefault(key, {}).update(message.get("policies", {}))
                self.cache.move_to_end(key)
                self.value_cache.setdefault(key, {}).update(message.get("outcomes", {}))
                if message.get("complete") or message.get("error"):
                    self._prefetch_active = None
                    self._busy = False
                    self._trim_cache()
                    if not self.cache_timer.isActive():
                        self.cache_timer.start()
                    if message.get("error"):
                        self.prefetch_queue = []
                        self._prefetch_iter = iter(())
                    if self._queued:
                        self._dispatch()
                continue
            if message.get("device"):
                self._set_device(message["device"])
            if message.get("ready"):
                self._ready = True
                self._dispatch()
            elif message.get("error"):
                if message.get("id") is None or message.get("id") == self._serial:
                    self.status.emit(message["error"])
                if message.get("id") is None:
                    self._failed = True
                else:
                    self._busy = False
                    if self._queued:
                        self._dispatch()
            elif (self._active and message.get("id") == self._active[1]["id"]
                  and message.get("id") != self._serial):
                # Navigation makes a result stale for display, but it remains
                # valid for the position that requested it.
                key = self._active[0][0]
                self.cache.setdefault(key, {}).update(message.get("policies", {}))
                self.value_cache.setdefault(key, {}).update(message.get("outcomes", {}))
                self.cache.move_to_end(key)
                if message.get("complete"):
                    self._trim_cache()
                    if not self.cache_timer.isActive():
                        self.cache_timer.start()
            elif self._active and message.get("id") == self._serial == self._active[1]["id"]:
                self.outcomes.update(message.get("outcomes", {}))
                self.value_cache[self._active[0][0]] = self.outcomes.copy()
                self.policies.update(message.get("policies", {}))
                self.cache[self._active[0][0]] = self.policies.copy()
                self.changed.emit(self.policies)
                if message.get("complete"):
                    self.status.emit(f"Maia-3 79M · {self.device_label}")
                    self._trim_cache()
                    if not self.cache_timer.isActive():
                        self.cache_timer.start()
            if message.get("complete"):
                self._busy = False
                if self._queued:
                    self._dispatch()

    def _flush_background_cache(self):
        if self._busy or self._queued or self.foreground_busy():
            self.cache_timer.start()
        else:
            self._save_cache()

    def _trim_cache(self):
        while len(self.cache) > 128:
            key, _ = self.cache.popitem(last=False)
            self.value_cache.pop(key, None)

    def _save_cache(self):
        self.cache_timer.stop()
        self._trim_cache()
        try:
            self.directory.mkdir(parents=True, exist_ok=True)
            temporary = self.cache_path.with_suffix(".tmp")
            temporary.write_text(json.dumps({"model": MODEL_REVISION, "positions": self.cache, "outcomes": self.value_cache}), encoding="utf-8")
            temporary.replace(self.cache_path)
        except OSError:
            pass

    def _retry_cpu(self):
        if not self._external or self._cpu_retry:
            return False
        self._prefetch_active = None
        self.prefetch_queue = []
        self._prefetch_iter = iter(())
        self._buffer = b""
        self._cpu_retry = True
        self._set_device("not loaded")
        if self._active and not self._queued:
            self._queued = self._active
        self._active = None
        self._ready = self._busy = self._failed = False
        self.status.emit("GPU worker unavailable · retrying bundled CPU")
        QTimer.singleShot(0, self._dispatch)
        return True

    def _error(self, error):
        if error != QProcess.ProcessError.FailedToStart:
            return
        if not self._closing:
            if self._retry_cpu():
                return
            self._failed = True
            self.status.emit("Maia could not start. The Stockfish analysis remains available.")

    def _finished(self, *args):
        self._ready = False
        self._set_device("not loaded")
        if not self._closing:
            if self._retry_cpu():
                return
            self._failed = True
            self.status.emit("Maia worker stopped. Disable and enable Maia to retry.")

    def stop(self):
        if self.cache_timer.isActive():
            self._save_cache()
        self._buffer = b""
        self.prefetch_queue = []
        self._prefetch_iter = iter(())
        self._prefetch_active = None
        self.debounce.stop()
        self._serial += 1
        self._active = self._queued = None
        self._closing = True
        self.process.kill()
        self.process.waitForFinished(1000)
        self._closing = False
        self._failed = False
        self._cpu_retry = False
        self._ready = False
        self._busy = False
        self._set_device("not loaded")
        self.ratings = getattr(self, "ratings", RATINGS)
        self.outcomes = {}
        self.policies = {}
        self.changed.emit({})

    def _set_device(self, value):
        if isinstance(value, str) and value and value != self.device_label:
            self.device_label = value
            self.device_changed.emit(value)
