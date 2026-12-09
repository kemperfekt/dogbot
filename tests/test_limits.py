"""Basic protection (story 4.3): every limit of the chat API with a simulated model."""

from datetime import date

from dogbot import limits
from dogbot.agent import Agent
from dogbot.api import create_app
from dogbot.limits import RateLimit, client_ip
from dogbot.sessions import Sessions
from starlette.testclient import TestClient

from tests.test_api import FakeModel


class Clock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


def api(model: FakeModel, rate: RateLimit | None = None) -> TestClient:
    return TestClient(create_app(Agent(), model, Sessions(), rate or RateLimit()))


def test_message_longer_than_the_limit_is_413_without_a_model_call() -> None:
    model = FakeModel()
    client = api(model)
    too_long = client.post("/chat", json={"message": "x" * (limits.MAX_MESSAGE_CHARS + 1)})
    assert too_long.status_code == 413
    assert client.post("/chat", json={"message": "x" * limits.MAX_MESSAGE_CHARS}).is_success
    assert len(model.requests) == 1


def test_body_larger_than_the_limit_is_413() -> None:
    body = b'{"message": "' + b"x" * limits.MAX_BODY_BYTES + b'"}'
    assert api(FakeModel()).post("/chat", content=body).status_code == 413


def test_rate_limit_per_ip_with_retry_after() -> None:
    model = FakeModel()
    client = api(model, RateLimit(per_ip=((60, 2),), per_day=100))
    send = lambda ip: client.post(  # noqa: E731
        "/chat", json={"message": "Hallo"}, headers={"X-Forwarded-For": f"6.6.6.6, {ip}"}
    )
    assert send("1.1.1.1").is_success and send("1.1.1.1").is_success
    blocked = send("1.1.1.1")
    assert blocked.status_code == 429 and 0 < int(blocked.headers["Retry-After"]) <= 61
    assert send("2.2.2.2").is_success  # other clients are not affected
    assert len(model.requests) == 3


def test_windows_slide_and_the_daily_cap_resets() -> None:
    clock, day = Clock(), [date(2026, 12, 9)]
    rate = RateLimit(per_ip=((60, 1), (3600, 2)), per_day=3, clock=clock, today=lambda: day[0])
    assert rate.check("a") is None
    assert rate.check("a")[0] == "ip"
    clock.now += 61
    assert rate.check("a") is None
    clock.now += 61
    assert rate.check("a") == ("ip", 3600 - 122 + 1)  # hourly window
    assert rate.check("b") is None
    assert rate.check("c") == ("day", 3600)  # three messages today
    day[0] = date(2026, 12, 10)
    assert rate.check("c") is None


def test_conversation_ends_after_the_turn_limit() -> None:
    model = FakeModel()
    client = api(model, RateLimit(per_ip=((60, 100),), per_day=100))
    session_id = client.post("/chat", json={"message": "1"}).json()["session_id"]
    for n in range(2, limits.MAX_TURNS + 1):
        assert client.post("/chat", json={"message": str(n), "session_id": session_id}).is_success
    over = client.post("/chat", json={"message": "mehr", "session_id": session_id})
    assert over.status_code == 409
    assert len(model.requests) == limits.MAX_TURNS
    assert client.post("/chat", json={"message": "neu"}).is_success


def test_client_ip_trusts_only_the_entry_the_ingress_added() -> None:
    assert client_ip("6.6.6.6, 1.2.3.4", "10.0.0.5") == "1.2.3.4"
    assert client_ip(None, "10.0.0.5") == "10.0.0.5"
    assert client_ip(" , ", None) == "unknown"
