"""Basic protection for the chat API (story 4.3, #24): hard limits only (ADR-002).

Every message costs money (about 0.045 USD with a cold prompt cache, about 0.007 USD
with a warm one), so the limits bound abuse and cost: message and body size, messages
per client IP, turns per conversation, messages per day for the whole instance, one
two trial conversations per visitor (cookie and client IP) and a daily budget in USD from
the usage OpenAI reports. The spend limit of the OpenAI project stays the last line.
Counters live in memory of the single instance and reset on restart. Client IPs are
kept only as salted hashes; the salt is random per process, so a restart forgets them.

Admission is atomic: a request takes its trial, its place in the day and a high
estimate of the cost before the model call, and gives back afterwards what it did not use.
"""

import hashlib
import secrets
import threading
import time
from collections import OrderedDict, deque
from datetime import UTC, datetime

MAX_MESSAGE_CHARS = 1000
MAX_BODY_BYTES = 8 * 1024
MAX_TURNS = 10  # user messages per conversation
PER_IP = ((60, 6), (3600, 40))  # (window in seconds, messages)
PER_DAY = 300  # messages per UTC day for the whole instance
MAX_TRACKED_IPS = 10_000
# Trial conversations per visitor: the cookie counts the conversations a browser has
# had, and a client IP may start at most this many conversations per window.
TRIALS_PER_VISITOR = 2
TRIAL_COOKIE = "wuffchat_trial"
TRIAL_COOKIE_SECONDS = 30 * 86400
CONVERSATIONS_PER_IP = (86400, TRIALS_PER_VISITOR)  # (window in seconds, conversations)
DAILY_BUDGET_USD = 0.50
# USD per 1M tokens (input, cached input, output) from developers.openai.com on
# 2026-12-11. A model without a price, or a response without usage, counts as a
# message with a cold cache so that the budget never undercounts.
PRICES = {"gpt-5.4-mini": (0.75, 0.075, 4.50)}
UNKNOWN_COST_USD = 0.05

_SALT = secrets.token_bytes(16)


def trials_used(cookie: str | None) -> int:
    """Trial conversations counted in the visitor's cookie; anything else counts as none."""
    return int(cookie) if cookie and cookie.isdigit() and len(cookie) < 3 else 0


def visitor(ip: str) -> str:
    """A salted hash of the client IP; the address itself is never stored."""
    return hashlib.sha256(_SALT + ip.encode("utf-8")).hexdigest()[:32]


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

    def check(self, ip: str) -> int | None:
        """Count one request; return the seconds to wait if the client is over a limit."""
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
                    return int(recent[0] + window - now) + 1
            hits.append(now)
            return None

    def take_day(self) -> bool:
        """Count one model call; False if the instance has used up its day."""
        with self._lock:
            if self._day != self.today():
                self._day, self._count = self.today(), 0
            if self._count >= self.per_day:
                return False
            self._count += 1
            return True


class Trials:
    """New conversations per visitor in a sliding window."""

    def __init__(self, limit=CONVERSATIONS_PER_IP, clock=time.monotonic):
        self.window, self.limit = limit
        self.clock = clock
        self._starts: OrderedDict[str, deque] = OrderedDict()
        self._lock = threading.Lock()

    def _recent(self, key: str) -> deque:
        starts = self._starts.pop(key, deque())
        while starts and starts[0] <= self.clock() - self.window:
            starts.popleft()
        if starts:
            self._starts[key] = starts  # most recently seen last
        while len(self._starts) > MAX_TRACKED_IPS:
            self._starts.popitem(last=False)
        return starts

    def take(self, key: str) -> float | None:
        """Count one conversation; return its start for `release`, None if over the limit."""
        with self._lock:
            starts = self._recent(key)
            if len(starts) >= self.limit:
                return None
            now = self.clock()
            starts.append(now)
            self._starts[key] = starts
            return now

    def release(self, key: str, start: float) -> None:
        """Give back a conversation that got no answer."""
        with self._lock:
            starts = self._recent(key)
            if start in starts:
                starts.remove(start)


def cost(model: str, usage: dict | None) -> float:
    """Cost of one model call in USD from the usage the API reports."""
    if model not in PRICES or not usage:
        return UNKNOWN_COST_USD
    price_in, price_cached, price_out = PRICES[model]
    total = usage.get("input_tokens", 0)
    cached = (usage.get("input_tokens_details") or {}).get("cached_tokens", 0)
    output = usage.get("output_tokens", 0)
    return ((total - cached) * price_in + cached * price_cached + output * price_out) / 1e6


class Budget:
    """Spend per UTC day for the whole instance; no model call once it is used up."""

    def __init__(self, per_day: float = DAILY_BUDGET_USD, today=None):
        self.per_day = per_day
        self.today = today or (lambda: datetime.now(UTC).date())
        self._day, self._spent = None, 0.0
        self._reserved = 0.0  # running calls, across midnight
        self._lock = threading.Lock()

    def _roll(self) -> None:
        if self._day != self.today():
            self._day, self._spent = self.today(), 0.0

    def reserve(self) -> bool:
        """Set aside a high estimate for one answer; False if the budget does not cover it."""
        with self._lock:
            self._roll()
            planned = self._spent + self._reserved + UNKNOWN_COST_USD
            if planned > self.per_day + 1e-9:  # tolerance for sums of floats
                return False
            self._reserved += UNKNOWN_COST_USD
            return True

    def settle(self, usd: float) -> None:
        """Replace one reservation by the real cost."""
        with self._lock:
            self._roll()
            self._reserved = max(0.0, self._reserved - UNKNOWN_COST_USD)
            self._spent += usd
