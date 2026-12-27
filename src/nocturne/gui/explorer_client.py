"""Non-blocking opening-explorer HTTP with cancellation, pacing and stale guards."""

import json
import math
import re
import time

from PySide6.QtCore import QObject, QTimer, QUrl, Signal, Qt
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkProxyFactory, QNetworkReply, QNetworkRequest

from .. import __version__
from ..explorer import CACHE_AGE, EXPLORER_URL, GAME_ID, MAX_RESPONSE, parse_statistics


class ExplorerClient(QObject):
    result = Signal(str, dict, str)
    status = Signal(str, str)
    unavailable = Signal(str)

    def __init__(self, cache, parent=None, *, base_url=None, debounce_ms=350, interval_ms=1000, timeout_ms=10000):
        super().__init__(parent)
        self.cache = cache
        self.base_url = base_url
        self.debounce_ms, self.interval_ms, self.timeout_ms = debounce_ms, interval_ms, timeout_ms
        QNetworkProxyFactory.setUseSystemConfiguration(True)
        self.network = QNetworkAccessManager(self)
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self._send)
        self.deadline = QTimer(self)
        self.deadline.setSingleShot(True)
        self.deadline.timeout.connect(self._timeout)
        self.prefetch_timer = QTimer(self)
        self.prefetch_timer.setSingleShot(True)
        self.prefetch_timer.timeout.connect(self._send_prefetch)
        self._prefetch = []
        self.foreground_ready = False
        self.reply = None
        self.query = None
        self.generation = 0
        self.last_sent = -math.inf
        self._send_after = -math.inf
        self._service_deadlines = {}
        self._pacing_peer = None
        self._yield_to_peer = False
        self.saved = None
        self._lichess_token = ""

    def prioritize_over(self, background):
        self._pacing_peer = background
        background._pacing_peer = self
        background._yield_to_peer = True
        background._service_deadlines = self._service_deadlines

    @property
    def blocked_until(self):
        service = self.query.source if self.query and self.query.source in ("chessdb", "tablebase") else "lichess"
        return self._service_deadlines.get(service, 0)

    @blocked_until.setter
    def blocked_until(self, value):
        service = self.query.source if self.query and self.query.source in ("chessdb", "tablebase") else "lichess"
        self._service_deadlines[service] = value

    @property
    def has_lichess_token(self):
        return bool(self._lichess_token)

    def set_lichess_token(self, token):
        token = token.strip()
        if token and not re.fullmatch(r"[A-Za-z0-9._~+/=-]{1,512}", token):
            raise ValueError("Enter a single-line Lichess access token")
        self._lichess_token = token

    def request_for(self, query):
        return self._request(query.url(self.base_url), b"application/json", query.source in ("masters", "lichess"))

    def game_request(self, source, game_id):
        if source not in ("masters", "lichess") or not GAME_ID.fullmatch(game_id):
            raise ValueError("Invalid Lichess game")
        url = (f"{EXPLORER_URL}/masters/pgn/{game_id}" if source == "masters"
               else f"https://lichess.org/game/export/{game_id}?clocks=false&evals=false")
        return self._request(url, b"application/x-chess-pgn", source == "masters")

    def _request(self, url, accept, lichess_explorer):
        request = QNetworkRequest(QUrl(url))
        request.setRawHeader(b"Accept", accept)
        request.setRawHeader(b"User-Agent", f"HogwartsChessAnalysis/{__version__} (database explorer)".encode())
        official_lichess = (lichess_explorer and request.url().scheme() == "https"
                            and request.url().host() == "explorer.lichess.org" and request.url().port(443) == 443)
        if official_lichess and self._lichess_token:
            request.setRawHeader(b"Authorization", b"Bearer " + self._lichess_token.encode())
        request.setAttribute(QNetworkRequest.Attribute.RedirectPolicyAttribute,
                             QNetworkRequest.RedirectPolicy.SameOriginRedirectPolicy if official_lichess else
                             QNetworkRequest.RedirectPolicy.NoLessSafeRedirectPolicy)
        request.setTransferTimeout(self.timeout_ms)
        return request

    def cancel(self):
        self.generation += 1
        self.timer.stop()
        self.deadline.stop()
        self.prefetch_timer.stop()
        self._prefetch.clear()
        self.foreground_ready = False
        reply, self.reply = self.reply, None
        if reply:
            reply.abort()
            reply.deleteLater()

    def load(self, query, force=False, *, allow_stale=True):
        self.cancel()
        self.query = query
        self.saved = None
        cached = self.cache.get(query.key)
        if cached and (allow_stale or 0 <= time.time() - cached[0] < CACHE_AGE):
            try:
                stamp, data = cached
                self.saved = parse_statistics(data, query)
                origin = "Cached · " + time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp))
                self.result.emit(query.key, self.saved, origin)
                if not force and time.time() - stamp < CACHE_AGE:
                    self.foreground_ready = True
                    self.status.emit(query.key, origin)
                    return
            except (ValueError, OverflowError, OSError):
                self.saved = None
        if time.monotonic() < self.blocked_until:
            self._failed(f"{query.label} rate limit · retry in {math.ceil(self.blocked_until - time.monotonic())} s")
            return
        self.status.emit(query.key, f"Loading {query.label}…")
        wait = max(self.debounce_ms, self.interval_ms - (time.monotonic() - self.last_sent) * 1000)
        self._send_after = time.monotonic() + max(0, wait) / 1000
        self.timer.start(max(0, math.ceil(wait)))

    def _send(self):
        if self.query is None:
            return
        # Qt/platform timers can fire early. Enforce pacing using the clock at
        # dispatch, including debounce and Retry-After, rather than timer accuracy.
        wait = self._dispatch_wait(self._send_after)
        if wait:
            self.timer.start(wait)
            return
        self._begin_request(self.query)

    def _dispatch_wait(self, earliest=-math.inf):
        peer = self._pacing_peer
        if peer and (peer.reply is not None or (self._yield_to_peer and
                     (peer.timer.isActive() or peer.prefetch_timer.isActive()))):
            return 100
        last_sent = max(self.last_sent, peer.last_sent) if peer else self.last_sent
        due = max(earliest, last_sent + self.interval_ms / 1000, self.blocked_until)
        return max(0, math.ceil((due - time.monotonic()) * 1000))

    def prefetch(self, queries):
        self._prefetch = list({query.key: query for query in queries if query != self.query}.values())[:5]
        self._queue_prefetch()

    def _queue_prefetch(self):
        if (self._prefetch and self.foreground_ready and self.reply is None
                and not self.timer.isActive() and not self.prefetch_timer.isActive()
                and time.monotonic() >= self.blocked_until):
            self.prefetch_timer.start(max(1, self._dispatch_wait()))

    def _send_prefetch(self):
        if not self.foreground_ready or self.reply or self.timer.isActive() or time.monotonic() < self.blocked_until:
            return
        wait = self._dispatch_wait()
        if wait:
            self.prefetch_timer.start(wait)
            return
        while self._prefetch:
            query = self._prefetch.pop(0)
            cached = self.cache.get(query.key)
            if not cached or time.time() - cached[0] >= CACHE_AGE:
                self._begin_request(query, background=True)
                return

    def _begin_request(self, query, *, background=False):
        generation = self.generation
        request = self.request_for(query)
        self.last_sent = time.monotonic()
        reply = self.network.get(request)
        self.reply = reply
        reply._body = bytearray()
        reply._failure = ""
        reply._label = query.label
        reply.readyRead.connect(lambda: self._read(reply))
        reply.finished.connect(lambda: self._finished(reply, query, generation, background=background))
        self.deadline.start(self.timeout_ms)

    def _read(self, reply):
        reply._body.extend(bytes(reply.readAll()))
        if len(reply._body) > MAX_RESPONSE:
            reply._failure = f"{reply._label} response exceeds the size limit"
            reply.abort()

    def _timeout(self):
        if self.reply:
            self.reply._failure = f"{self.reply._label} request timed out"
            self.reply.abort()

    def _finished(self, reply, query, generation, *, background=False):
        if generation != self.generation or reply is not self.reply:
            reply.deleteLater()
            return
        self.deadline.stop()
        self.reply = None
        code = reply.attribute(QNetworkRequest.Attribute.HttpStatusCodeAttribute)
        if code == 429:
            try:
                seconds = int(bytes(reply.rawHeader("Retry-After")))
            except ValueError:
                seconds = 60
            seconds = max(60, min(3600, seconds))
            self.blocked_until = time.monotonic() + seconds
            self._request_failed(f"{query.label} rate limit · retry in {seconds} s", background)
        elif code in (401, 403) and query.source in ("masters", "lichess"):
            self._request_failed(f"{query.label} access token required · Database → Lichess access token…", background)
        elif reply._failure:
            self._request_failed(reply._failure, background)
        elif reply.error() != QNetworkReply.NetworkError.NoError or code != 200:
            self._request_failed(f"{query.label} unavailable (HTTP {code})" if code else
                                 f"{query.label} unavailable · check your connection", background)
        else:
            self._read(reply)
            try:
                if reply._failure:
                    raise ValueError(reply._failure)
                payload = json.loads(reply._body)
                if query.source == "chessdb" and isinstance(payload, dict) and payload.get("status") == "rate limit exceeded":
                    self.blocked_until = time.monotonic() + 60
                    self._request_failed("ChessDB rate limit · retry in 60 s", background)
                    reply.deleteLater()
                    return
                data = parse_statistics(payload, query)
                self.cache.put(query.key, data)
                if not background:
                    self.foreground_ready = True
                    self.result.emit(query.key, data, f"Live · {query.label}")
                    self.status.emit(query.key, f"Live · {query.label}")
                self._queue_prefetch()
            except (ValueError, TypeError, UnicodeError):
                self._request_failed(f"{query.label} returned invalid data", background)
        reply.deleteLater()

    def _request_failed(self, message, background):
        if background:
            self._prefetch.clear()
        else:
            self._failed(message)

    def _failed(self, message):
        if self.saved:
            message += " · showing saved statistics"
        key = self.query.key
        self.status.emit(key, message)
        if not self.saved:
            self.unavailable.emit(key)

    def close(self):
        self.cancel()
        self._lichess_token = ""
        self.cache.close()
