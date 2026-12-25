"""Admission to the chat: limits hold for unusual, invalid and simultaneous requests."""

import io
import threading
import urllib.error
from concurrent.futures import ThreadPoolExecutor

import pytest
from dogbot import openai_api
from dogbot.limits import Budget, RateLimit, Trials

from tests.test_api import FakeModel
from tests.test_limits import api, start


class SlowModel(FakeModel):
    """Answers only after `expected` calls arrived, or after a short wait."""

    def __init__(self, expected: int):
        super().__init__()
        self.barrier = threading.Barrier(expected)

    def __call__(self, body: dict) -> tuple[dict, float]:
        try:
            self.barrier.wait(0.5)
        except threading.BrokenBarrierError:
            pass
        return super().__call__(body)


def at_once(model: FakeModel, count: int, **parts) -> list[int]:
    """Status codes of simultaneous first messages, each from a new browser."""
    shared = api(model, **parts).app
    clients = [api(model) for _ in range(count)]
    for client in clients:
        client._transport.app = shared
    with ThreadPoolExecutor(count) as pool:
        return sorted(r.status_code for r in pool.map(start, clients))


def test_an_empty_session_id_counts_as_a_new_conversation() -> None:
    model = FakeModel()
    client = api(model, trials=Trials(limit=(86400, 1)))
    body = {"message": "Hallo", "session_id": ""}
    assert client.post("/chat", json=body).is_success
    assert client.post("/chat", json=body).status_code == 403
    assert len(model.requests) == 1


def test_simultaneous_first_messages_stay_within_the_trials() -> None:
    model = SlowModel(4)
    assert at_once(model, 4, trials=Trials(limit=(86400, 2))) == [200, 200, 403, 403]
    assert len(model.requests) == 2


def test_simultaneous_messages_stay_within_the_budget() -> None:
    model, trials = SlowModel(3), Trials(limit=(86400, 100))
    assert at_once(model, 3, trials=trials, budget=Budget(per_day=0.05)) == [200, 429, 429]
    assert len(model.requests) == 1


@pytest.mark.parametrize(
    "body", ["{", "{}", '{"message": "Hallo", "session_id": "unknown"}', '{"message": 1}']
)
def test_a_refused_request_does_not_count_against_the_day(body: str) -> None:
    client = api(FakeModel(), RateLimit(per_day=1))
    assert client.post("/chat", content=body).status_code in (400, 404)
    assert start(client).is_success
    assert start(client).status_code == 429


def test_a_refusal_for_the_day_gives_trial_and_session_back() -> None:
    budget, trials = Budget(per_day=0.05), Trials(limit=(86400, 2))
    client = api(FakeModel(), trials=trials, budget=budget)
    session_id = start(client).json()["session_id"]
    follow_up = {"message": "Und?", "session_id": session_id}
    codes = [client.post("/chat", json=follow_up).status_code for _ in range(2)]
    assert codes == [429, 429]  # not 409: the session is free again
    assert start(client).status_code == 429
    budget.per_day = 1.0  # the next day
    assert start(client).is_success


@pytest.mark.parametrize("path", ["/", "/static/index.html", "/static/app.js", "/unknown"])
def test_every_response_carries_the_page_policy(path: str) -> None:
    headers = api(FakeModel()).get(path).headers
    assert headers.get_list("content-security-policy") and headers["referrer-policy"]
    assert headers.get_list("x-content-type-options") == ["nosniff"]


@pytest.mark.parametrize("status", [401, 403])
def test_an_authentication_error_repeats_no_provider_text(
    monkeypatch: pytest.MonkeyPatch, status: int
) -> None:
    def refuse(request, timeout):
        text = b'{"error": {"code": "invalid_api_key", "message": "quoted text"}}'
        raise urllib.error.HTTPError(openai_api.URL, status, "", {}, io.BytesIO(text))

    monkeypatch.setenv("OPENAI_API_KEY", "test")
    monkeypatch.setattr(openai_api.urllib.request, "urlopen", refuse)
    with pytest.raises(RuntimeError) as caught:
        openai_api.create_response({})
    assert str(caught.value) == f"HTTP {status}: invalid_api_key"
