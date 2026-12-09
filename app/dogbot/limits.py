"""Basic protection for the chat API (story 4.3, #24): hard limits only (ADR-002).

Every message costs money (about 0.004 USD), so the limits bound abuse and cost:
message and body size, messages per client IP, turns per conversation and messages
per day for the whole instance. The spend limit of the OpenAI project stays the last line.
Counters live in memory of the single instance and reset on restart.
"""

import threading
import time
from collections import OrderedDict, deque
from datetime import UTC, datetime

MAX_MESSAGE_CHARS = 1000
MAX_BODY_BYTES = 8 * 1024
MAX_TURNS = 20  # user messages per conversation
PER_IP = ((60, 6), (3600, 40))  # (window in seconds, messages)
PER_DAY = 300  # messages per UTC day for the whole instance
MAX_TRACKED_IPS = 10_000


def client_ip(forwarded_for: str | None, peer: str | None) -> str:
    """The address the ingress saw: the last entry of X-Forwarded-For, else the peer.

    The ingress appends the address it received the request from; entries before it
    come from the client and can be forged (docs/deployment/requirements.md).
    """
    if forwarded_for:
        last = forwarded_for.split(",")[-1].strip()
        if last:
            return last
    return peer or "unknown"


class RateLimit:
    """Sliding windows per IP plus a daily cap for the instance."""

    def __init__(self, per_ip=PER_IP, per_day: int = PER_DAY, clock=time.monotonic, today=None):
        self.per_ip, self.per_day = per_ip, per_day
        self.clock = clock
        self.today = today or (lambda: datetime.now(UTC).date())
        self._hits: OrderedDict[str, deque] = OrderedDict()
        self._day, self._count = None, 0
        self._lock = threading.Lock()

    def check(self, ip: str) -> tuple[str, int] | None:
        """Count one message; return (reason, retry-after seconds) if it is over a limit."""
        with self._lock:
            now, longest = self.clock(), max(w for w, _ in self.per_ip)
            hits = self._hits.pop(ip, deque())
            while hits and hits[0] <= now - longest:
                hits.popleft()
            self._hits[ip] = hits  # most recently seen last
            while len(self._hits) > MAX_TRACKED_IPS:
                self._hits.popitem(last=False)
            for window, limit in self.per_ip:
                recent = [t for t in hits if t > now - window]
                if len(recent) >= limit:
                    return "ip", int(recent[0] + window - now) + 1
            if self._day != self.today():
                self._day, self._count = self.today(), 0
            if self._count >= self.per_day:
                return "day", 3600
            hits.append(now)
            self._count += 1
            return None
