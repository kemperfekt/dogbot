"""Basic protection (story 4.3): every limit of the chat API with a simulated model."""

from datetime import date

import pytest
from dogbot import limits
from dogbot.agent import Agent
from dogbot.api import create_app
from dogbot.limits import Budget, RateLimit, Trials, client_ip
from dogbot.sessions import Sessions
from starlette.testclient import TestClient

from tests.test_api import FakeModel

HTTPS_BROWSER = {"Origin": "https://testserver", "Sec-Fetch-Site": "same-origin"}


class Clock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


def api(
    model: FakeModel,
    rate: RateLimit | None = None,
    trials: Trials | None = None,
    budget: Budget | None = None,
) -> TestClient:
    # https so that the client sends the Secure trial cookie back, as a browser does.
    app = create_app(Agent(), model, Sessions(), rate or RateLimit(), trials, budget)
    return TestClient(app, base_url="https://testserver", headers=HTTPS_BROWSER)


def start(client: TestClient, ip: str = "1.1.1.1"):
    return client.post("/chat", json={"message": "Hallo"}, headers={"X-Forwarded-For": ip})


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
    session = {}

    def send(ip: str):
        body = {"message": "Hallo", **({"session_id": session[ip]} if ip in session else {})}
        response = client.post("/chat", json=body, headers={"X-Forwarded-For": f"6.6.6.6, {ip}"})
        session.setdefault(ip, response.json().get("session_id"))
        return response

    assert send("1.1.1.1").is_success and send("1.1.1.1").is_success
    blocked = send("1.1.1.1")
    assert blocked.status_code == 429 and 0 < int(blocked.headers["Retry-After"]) <= 61
    client.cookies.clear()  # another browser
    assert send("2.2.2.2").is_success  # other clients are not affected
    assert len(model.requests) == 3


def test_windows_slide_and_the_daily_cap_resets() -> None:
    clock, day = Clock(), [date(2026, 12, 9)]
    rate = RateLimit(per_ip=((60, 1), (3600, 2)), per_day=3, clock=clock, today=lambda: day[0])
    assert rate.check("a") is None
    assert rate.check("a") == 61
    clock.now += 61
    assert rate.check("a") is None
    clock.now += 61
    assert rate.check("a") == 3600 - 122 + 1  # hourly window
    assert rate.check("b") is None
    assert [rate.take_day() for _ in range(4)] == [True, True, True, False]
    day[0] = date(2026, 12, 10)
    assert rate.take_day()


def test_conversation_ends_after_the_turn_limit() -> None:
    model = FakeModel()
    client = api(model, RateLimit(per_ip=((60, 100),), per_day=100))
    session_id = client.post("/chat", json={"message": "1"}).json()["session_id"]
    for n in range(2, limits.MAX_TURNS + 1):
        assert client.post("/chat", json={"message": str(n), "session_id": session_id}).is_success
    over = client.post("/chat", json={"message": "mehr", "session_id": session_id})
    assert over.status_code == 403 and over.json()["code"] == "trial_over"
    assert len(model.requests) == limits.MAX_TURNS


def test_the_first_answer_sets_the_trial_cookie() -> None:
    first = start(api(FakeModel()))
    cookie = first.headers["set-cookie"].lower()
    assert first.is_success and cookie.startswith(f"{limits.TRIAL_COOKIE}=1")
    assert all(part in cookie for part in ("httponly", "secure", "samesite=strict", "max-age"))


def test_a_browser_gets_two_trial_conversations() -> None:
    model = FakeModel()
    client = api(model, trials=Trials(limit=(86400, 100)))
    session_id = start(client).json()["session_id"]
    second = start(client, "2.2.2.2")  # another network, same browser
    assert second.is_success and second.headers["set-cookie"].startswith(f"{limits.TRIAL_COOKIE}=2")
    third = start(client, "3.3.3.3")
    assert third.status_code == 403 and third.json()["code"] == "trial_over"
    follow_up = client.post("/chat", json={"message": "Und?", "session_id": session_id})
    assert follow_up.is_success  # a running conversation goes on
    assert len(model.requests) == 3


@pytest.mark.parametrize("cookie", ["", "x", "-1", "999", "1.5"])
def test_a_forged_cookie_counts_as_none(cookie: str) -> None:
    assert limits.trials_used(cookie) == 0
    assert limits.trials_used("2") == 2


def test_a_client_ip_starts_a_limited_number_of_conversations() -> None:
    model, trials = FakeModel(), Trials(limit=(86400, 2))
    fresh = lambda: api(model, trials=trials)  # noqa: E731  a new browser without cookie
    assert start(fresh()).is_success and start(fresh()).is_success
    third = start(fresh())
    assert third.status_code == 403 and third.json()["code"] == "trial_over"
    assert start(fresh(), "2.2.2.2").is_success
    assert len(model.requests) == 3


def test_trials_per_ip_slide_and_store_no_address() -> None:
    clock = Clock()
    trials = Trials(limit=(100, 1), clock=clock)
    key = limits.visitor("1.2.3.4")
    assert "1.2.3.4" not in key and key == limits.visitor("1.2.3.4")
    assert trials.take(key) is not None
    assert trials.take(key) is None
    clock.now += 101
    start = trials.take(key)
    assert start is not None
    trials.release(key, start)
    assert trials.take(key) is not None


def test_a_failed_first_answer_does_not_use_up_the_trial() -> None:
    trials, budget = Trials(limit=(86400, 1)), Budget(per_day=0.05)
    failed = start(api(FakeModel(fail=True), trials=trials, budget=budget))
    assert failed.status_code == 502 and "set-cookie" not in failed.headers
    assert start(api(FakeModel(), trials=trials, budget=budget)).is_success


def test_no_model_call_once_the_daily_budget_is_spent() -> None:
    day = [date(2026, 12, 11)]
    budget = Budget(per_day=0.10, today=lambda: day[0])
    model = FakeModel()  # reports no usage, so every answer counts as 0.05 USD
    client = api(model, budget=budget, trials=Trials(limit=(86400, 100)))
    assert start(client, "1.1.1.1").is_success
    assert start(api(model, budget=budget), "2.2.2.2").is_success
    resting = start(api(model, budget=budget), "3.3.3.3")
    assert resting.status_code == 429 and resting.headers["Retry-After"] == "3600"
    assert len(model.requests) == 2
    day[0] = date(2026, 12, 12)
    assert budget.reserve()


def test_cost_from_usage() -> None:
    usage = {"input_tokens": 60_000, "input_tokens_details": {"cached_tokens": 59_000}}
    usage["output_tokens"] = 500
    expected = (1_000 * 0.75 + 59_000 * 0.075 + 500 * 4.50) / 1e6
    assert limits.cost("gpt-5.4-mini", usage) == pytest.approx(expected)
    assert limits.cost("gpt-5.4-mini", {}) == limits.UNKNOWN_COST_USD
    assert limits.cost("other-model", usage) == limits.UNKNOWN_COST_USD


def test_client_ip_trusts_only_the_entry_the_ingress_added() -> None:
    assert client_ip("6.6.6.6, 1.2.3.4", "10.0.0.5") == "1.2.3.4"
    assert client_ip(None, "10.0.0.5") == "10.0.0.5"
    assert client_ip(" , ", None) == "unknown"
