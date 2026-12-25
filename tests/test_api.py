"""Chat API (story 2.4) with a simulated model."""

import threading
from urllib.robotparser import RobotFileParser

import pytest
from dogbot.agent import Agent
from dogbot.api import create_app
from dogbot.sessions import Busy, Sessions
from starlette.testclient import TestClient

# Headers a browser sends with fetch() from the chat page.
BROWSER = {"Origin": "http://testserver", "Sec-Fetch-Site": "same-origin"}
REASONING = {"type": "reasoning", "encrypted_content": "x"}


class FakeModel:
    def __init__(self, fail: bool = False):
        self.fail = fail
        self.requests: list[dict] = []

    def __call__(self, body: dict) -> tuple[dict, float]:
        self.requests.append(body)
        if self.fail:
            raise RuntimeError("HTTP 500: secret detail")
        text = f"Antwort {len(self.requests)}"
        message = {"type": "message", "content": [{"type": "output_text", "text": text}]}
        return {"output": [REASONING, message], "usage": {}}, 0.1


def client(model: FakeModel, sessions: Sessions | None = None) -> TestClient:
    app = create_app(Agent(), model, Sessions() if sessions is None else sessions)
    return TestClient(app, headers=BROWSER)


def test_chat_keeps_the_history_per_session() -> None:
    model = FakeModel()
    api = client(model)
    first = api.post("/chat", json={"message": "Mein Hund bellt."})
    assert first.status_code == 200
    session_id = first.json()["session_id"]
    assert first.json()["answer"] == "Antwort 1"
    second = api.post("/chat", json={"message": "Und nachts?", "session_id": session_id})
    assert second.json() == {"session_id": session_id, "answer": "Antwort 2"}
    history = model.requests[1]["input"]
    assert history[0] == {"role": "user", "content": "Mein Hund bellt."}
    assert history[1] == REASONING
    assert history[-1] == {"role": "user", "content": "Und nachts?"}
    other = api.post("/chat", json={"message": "Hallo"})
    assert other.json()["session_id"] != session_id
    assert model.requests[2]["input"] == [{"role": "user", "content": "Hallo"}]


@pytest.mark.parametrize(
    "body", [{}, {"message": "  "}, {"message": 3}, {"message": "x", "session_id": 1}, [1]]
)
def test_rejects_invalid_requests(body: object) -> None:
    assert client(FakeModel()).post("/chat", json=body).status_code == 400


def test_unknown_session_is_404() -> None:
    response = client(FakeModel()).post("/chat", json={"message": "x", "session_id": "nope"})
    assert response.status_code == 404


def test_model_error_is_502_without_details_and_keeps_the_session() -> None:
    sessions = Sessions()
    api = client(FakeModel(fail=True), sessions)
    response = api.post("/chat", json={"message": "Hallo"})
    assert response.status_code == 502
    assert "secret" not in response.text
    (session_id,) = sessions._sessions
    assert sessions.take(session_id) == []  # not busy, nothing appended


def test_healthz_does_not_call_the_model() -> None:
    model = FakeModel()
    response = client(model).get("/healthz")
    assert response.status_code == 200 and response.text == "ok"
    assert model.requests == []


def test_sessions_are_bounded_and_expire() -> None:
    sessions = Sessions(max_sessions=2)
    first, second, third = sessions.start(), sessions.start(), sessions.start()
    assert len(sessions) == 2 and sessions.take(first) is None
    assert sessions.take(third) == []
    with pytest.raises(Busy):
        sessions.take(third)
    sessions.finish(third, [{"role": "user", "content": "x"}])
    assert sessions.take(third) == [{"role": "user", "content": "x"}]
    idle = Sessions(idle_seconds=-1)
    gone = idle.start()
    assert idle.take(gone) is None
    assert second


def test_parallel_message_on_a_busy_session_is_409() -> None:
    entered, release = threading.Event(), threading.Event()

    class SlowModel(FakeModel):
        def __call__(self, body: dict) -> tuple[dict, float]:
            entered.set()
            release.wait(5)
            return super().__call__(body)

    sessions = Sessions()
    session_id = sessions.start()
    api = client(SlowModel(), sessions)
    results = []
    worker = threading.Thread(
        target=lambda: results.append(
            api.post("/chat", json={"message": "a", "session_id": session_id})
        )
    )
    worker.start()
    entered.wait(5)
    busy = api.post("/chat", json={"message": "b", "session_id": session_id})
    release.set()
    worker.join(5)
    assert busy.status_code == 409
    assert results[0].status_code == 200


@pytest.mark.parametrize(
    "headers",
    [
        {"Origin": "", "Sec-Fetch-Site": ""},  # a script that sends neither
        {"Origin": "https://evil.example", "Sec-Fetch-Site": "cross-site"},
        {"Origin": "http://testserver", "Sec-Fetch-Site": "cross-site"},
        {"Origin": "http://other.example", "Sec-Fetch-Site": "same-origin"},
    ],
)
def test_only_requests_from_the_chat_page_reach_the_model(headers: dict) -> None:
    model = FakeModel()
    api = client(model)
    for name, value in headers.items():
        if value:
            api.headers[name] = value
        else:
            del api.headers[name]
    response = api.post("/chat", json={"message": "Hallo"})
    assert response.status_code == 403 and "code" not in response.json()
    assert model.requests == []


def test_a_browser_without_sec_fetch_site_is_accepted() -> None:
    api = client(FakeModel())
    del api.headers["Sec-Fetch-Site"]  # Safari before 16.4
    assert api.post("/chat", json={"message": "Hallo"}).is_success


def test_search_engines_can_read_the_noindex() -> None:
    api = client(FakeModel())
    rules = RobotFileParser()
    rules.parse(api.get("/robots.txt").text.splitlines())
    for crawler in ("Googlebot", "bingbot", "OAI-SearchBot"):
        assert rules.can_fetch(crawler, "/") and rules.can_fetch(crawler, "/static/app.js")
        assert not rules.can_fetch(crawler, "/chat")
    for crawler in ("GPTBot", "ClaudeBot", "CCBot"):
        assert not rules.can_fetch(crawler, "/")
    for path in ("/", "/static/app.js", "/robots.txt", "/healthz", "/missing"):
        assert api.get(path).headers["x-robots-tag"] == "noindex, nofollow", path


@pytest.mark.parametrize("method", ["GET", "HEAD", "OPTIONS"])
def test_a_crawler_visit_never_calls_the_model(method: str) -> None:
    model = FakeModel()
    api = TestClient(create_app(Agent(), model, Sessions()))  # no browser headers
    for path in ("/", "/chat", "/chat?message=Hallo", "/robots.txt", "/healthz", "/static/app.js"):
        api.request(method, path, headers={"User-Agent": "Googlebot/2.1"})
    api.post("/chat", json={"message": "Hallo"}, headers={"User-Agent": "Googlebot/2.1"})
    assert model.requests == []
