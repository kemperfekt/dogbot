"""Chat sessions in memory (story 2.4): the message history per session, nothing else.

ADR-002 allows no conversation state in code apart from the history. Sessions live in
the memory of the single instance (replicas 0 or 1, docs/deployment/requirements.md);
a restart ends running conversations. The history stays on the server so that a client
cannot forge Balu's earlier answers. Hard limits bound memory: idle sessions expire,
and the oldest session gives way when the store is full.
"""

import secrets
import threading
import time
from collections import OrderedDict
from dataclasses import dataclass, field


@dataclass
class Session:
    history: list = field(default_factory=list)
    used: float = field(default_factory=time.monotonic)
    busy: bool = False


class Busy(Exception):
    """The session is still waiting for Balu's previous answer."""


class Sessions:
    def __init__(self, max_sessions: int = 500, idle_seconds: float = 3600):
        self.max_sessions, self.idle_seconds = max_sessions, idle_seconds
        self._sessions: OrderedDict[str, Session] = OrderedDict()
        self._lock = threading.Lock()

    def __len__(self) -> int:
        return len(self._sessions)

    def start(self) -> str:
        with self._lock:
            self._expire()
            while len(self._sessions) >= self.max_sessions:
                self._sessions.popitem(last=False)
            session_id = secrets.token_urlsafe(16)
            self._sessions[session_id] = Session()
            return session_id

    def take(self, session_id: str) -> list | None:
        """A copy of the history for the next answer, or None if the session is unknown."""
        with self._lock:
            self._expire()
            session = self._sessions.get(session_id)
            if session is None:
                return None
            if session.busy:
                raise Busy(session_id)
            session.busy = True
            return list(session.history)

    def finish(self, session_id: str, new_items: list | None) -> None:
        """Append the turn (None if it failed) and release the session."""
        with self._lock:
            session = self._sessions.get(session_id)
            if session is None:
                return
            if new_items:
                session.history.extend(new_items)
            session.busy = False
            session.used = time.monotonic()
            self._sessions.move_to_end(session_id)

    def _expire(self) -> None:
        limit = time.monotonic() - self.idle_seconds
        for session_id in [k for k, s in self._sessions.items() if s.used < limit and not s.busy]:
            del self._sessions[session_id]
