"""Chat UI (story 4.2, ADR-010): served by the API, talks to /chat, ships no keys."""

import re

from dogbot.agent import Agent
from dogbot.api import STATIC, create_app
from dogbot.sessions import Sessions
from starlette.testclient import TestClient

from tests.test_api import BROWSER, FakeModel

KEY = re.compile(r"sk-[A-Za-z0-9_-]{16,}|OPENAI_API_KEY|Bearer ", re.IGNORECASE)


def client() -> TestClient:
    return TestClient(create_app(Agent(), FakeModel(), Sessions()), headers=BROWSER)


def test_page_and_assets_are_served_with_a_strict_policy() -> None:
    api = client()
    page = api.get("/")
    assert page.status_code == 200 and "text/html" in page.headers["content-type"]
    assert "default-src 'self'" in page.headers["content-security-policy"]
    assert "/static/app.js" in page.text and "/static/style.css" in page.text
    assert api.get("/static/app.js").status_code == 200
    assert api.get("/static/style.css").status_code == 200


def test_page_talks_only_to_chat_and_shows_answers_as_text() -> None:
    script = (STATIC / "app.js").read_text(encoding="utf-8")
    assert re.findall(r'fetch\("([^"]+)"', script) == ["/chat"]
    assert "innerHTML" not in script.replace("never innerHTML", "")
    assert "textContent" in script


def test_shipped_files_contain_no_keys() -> None:
    for path in STATIC.iterdir():
        assert not KEY.search(path.read_text(encoding="utf-8")), path.name


def test_page_shows_the_contact_note_after_the_trial_conversations() -> None:
    script = (STATIC / "app.js").read_text(encoding="utf-8")
    assert 'data.code === "trial_over"' in script
    assert 'CONTACT = "mailto:post@philippkemper.de?subject=WuffChat"' in script
    assert "Deine zwei Probegespräche sind aufgebraucht." in script
    assert "Your two trial conversations are used up." in script


def test_page_shows_the_wuffchat_mark_as_logo_and_icon() -> None:
    api = client()
    page = api.get("/").text
    assert '<img src="/static/wuffchat.svg"' in page
    assert 'rel="icon" href="/static/wuffchat.svg"' in page
    assert api.get("/static/wuffchat.svg").status_code == 200


def test_page_states_that_balu_is_an_ai_before_the_first_message() -> None:
    # Q8 (EU AI Act Art. 50); the daily probe of the platform looks for the same phrase.
    page = client().get("/").text
    notice = page.index("Balu ist eine KI")
    assert notice < page.index('id="chat"')
