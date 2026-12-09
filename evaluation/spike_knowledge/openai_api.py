"""Minimal client for the OpenAI Responses API (standard library only, spike code)."""

import json
import os
import time
import urllib.error
import urllib.request

URL = "https://api.openai.com/v1/responses"
RETRY_STATUS = {429, 500, 502, 503, 504}


def create_response(body: dict, attempts: int = 5) -> tuple[dict, float]:
    """POST a request; return the response and the seconds it took. Never logs the key."""
    headers = {
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        "Content-Type": "application/json",
    }
    data = json.dumps(body).encode("utf-8")
    for attempt in range(attempts):
        request = urllib.request.Request(URL, data=data, headers=headers, method="POST")
        start = time.monotonic()
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                return json.load(response), time.monotonic() - start
        except urllib.error.HTTPError as error:
            detail = json.loads(error.read() or b"{}").get("error") or {}
            if error.code in RETRY_STATUS and attempt < attempts - 1:
                time.sleep(2**attempt * 3)
                continue
            raise RuntimeError(
                f"HTTP {error.code}: {detail.get('message', 'no message')}"
            ) from None
        except (urllib.error.URLError, TimeoutError):
            if attempt == attempts - 1:
                raise
            time.sleep(2**attempt * 3)
    raise RuntimeError("unreachable")


def output_text(response: dict) -> str:
    return "".join(
        part.get("text", "")
        for item in response.get("output", [])
        if item.get("type") == "message"
        for part in item.get("content", [])
        if part.get("type") == "output_text"
    ).strip()
