"""In-cluster check (story 5.1, #25): send one message to the running API, print Balu's answer.

Run inside the pod, so nothing long has to be typed:
    kubectl -n dogbot exec deploy/dogbot -- python -m dogbot.ping
Costs about 0.004 USD per call and counts towards the limits (app/dogbot/limits.py).
"""

import json
import sys
import urllib.error
import urllib.request

URL = "http://localhost:8000/chat"
MESSAGE = "Hallo Balu, warum bellt mein Hund den Postboten an?"


def main(argv: list[str] | None = None) -> int:
    message = " ".join(sys.argv[1:] if argv is None else argv) or MESSAGE
    request = urllib.request.Request(
        URL,
        data=json.dumps({"message": message}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            print(json.load(response)["answer"])
    except urllib.error.HTTPError as error:
        print(f"HTTP {error.code}: {error.read().decode('utf-8', 'replace')}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
