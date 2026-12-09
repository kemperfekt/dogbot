"""Agent core (story 2.3) with a simulated model."""

from dogbot import prompt
from dogbot.agent import Agent

USAGE = {"input_tokens": 1000, "output_tokens": 50}
REASONING = {"type": "reasoning", "encrypted_content": "x"}


class FakeModel:
    def __init__(self, *texts: str):
        self.texts = list(texts)
        self.requests: list[dict] = []

    def __call__(self, body: dict) -> tuple[dict, float]:
        self.requests.append({**body, "input": list(body["input"])})
        text = self.texts.pop(0)
        message = {"type": "message", "content": [{"type": "output_text", "text": text}]}
        return {"output": [REASONING, message], "usage": USAGE}, 1.5


def test_one_call_per_message_with_prompt_knowledge_and_history() -> None:
    model = FakeModel("Wuff, ich jage gern.")
    history = [{"role": "user", "content": "Warum jagt mein Hund Katzen?"}]
    answer = Agent().answer(history, model)
    assert answer.text == "Wuff, ich jage gern."
    assert answer.usage == USAGE and answer.seconds == 1.5
    (request,) = model.requests
    assert request["model"] == "gpt-5.4-mini"
    assert request["input"] == history
    assert request["store"] is False
    assert request["instructions"].startswith(prompt.system_prompt())
    assert "# Wissensbasis" in request["instructions"]
    assert "## Jagdinstinkt" in request["instructions"]


def test_history_is_owned_by_the_caller() -> None:
    model = FakeModel("Erste Antwort.", "Zweite Antwort.")
    agent = Agent()
    history = [{"role": "user", "content": "Hallo"}]
    first = agent.answer(history, model)
    assert len(history) == 1  # the agent keeps no state and does not change the history
    history += [*first.output, {"role": "user", "content": "Und weiter?"}]
    agent.answer(history, model)
    assert model.requests[1]["input"][1] == REASONING  # earlier reasoning travels along
    assert model.requests[1]["input"][-1] == {"role": "user", "content": "Und weiter?"}


def test_prompt_version_changes_with_prompt_and_keys_the_cache() -> None:
    assert Agent().prompt_version == Agent().prompt_version
    assert Agent().prompt_version != Agent(prompt="anders").prompt_version
    model = FakeModel("Wuff.")
    agent = Agent()
    agent.answer([{"role": "user", "content": "Hallo"}], model)
    assert model.requests[0]["prompt_cache_key"] == f"balu-{agent.prompt_version}"
