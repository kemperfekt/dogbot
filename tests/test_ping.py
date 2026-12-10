"""In-cluster check: posts one message to the local API and prints the answer."""

import io
import json
import urllib.error

import pytest
from dogbot import ping


def test_ping_posts_a_message_and_prints_the_answer(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture
) -> None:
    sent = []

    def urlopen(request, timeout):
        sent.append(json.loads(request.data))
        return io.BytesIO(json.dumps({"session_id": "s", "answer": "Wuff!"}).encode())

    monkeypatch.setattr(ping.urllib.request, "urlopen", urlopen)
    assert ping.main([]) == 0
    assert sent == [{"message": ping.MESSAGE}]
    assert ping.main(["Hallo"]) == 0
    assert sent[1] == {"message": "Hallo"}
    assert capsys.readouterr().out == "Wuff!\nWuff!\n"


def test_ping_reports_http_errors(monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    def urlopen(request, timeout):
        raise urllib.error.HTTPError(ping.URL, 502, "Bad", {}, io.BytesIO(b'{"error":"x"}'))

    monkeypatch.setattr(ping.urllib.request, "urlopen", urlopen)
    assert ping.main([]) == 1
    assert "HTTP 502" in capsys.readouterr().out
