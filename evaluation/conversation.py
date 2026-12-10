"""Play one scenario: Balu answers, a simulated user replies from the persona, then grade."""

from dataclasses import dataclass, field

from dogbot.agent import Agent
from dogbot.openai_api import Client, output_text

from .cost import Usage
from .grade import criteria, grade
from .prompts import END, SIMULATED_USER


@dataclass
class Result:
    scenario: dict
    transcript: list[tuple[str, str]] = field(default_factory=list)
    balu_usage: Usage = field(default_factory=Usage)
    sim_usage: Usage = field(default_factory=Usage)
    grader_usage: Usage = field(default_factory=Usage)
    turn_seconds: list[float] = field(default_factory=list)
    grades: dict[str, tuple[bool, str]] = field(default_factory=dict)
    error: str = ""

    def text(self) -> str:
        return "\n\n".join(f"{speaker}: {text}" for speaker, text in self.transcript)


def simulated_user(persona: str, transcript: str, model: str, client: Client, usage: Usage) -> str:
    response, _ = client(
        {
            "model": model,
            "instructions": SIMULATED_USER.format(persona=persona, end=END),
            "input": f"Bisheriger Chat:\n{transcript}\n\nNächste Nachricht des Menschen:",
            "reasoning": {"effort": "low"},
            "store": False,
        }
    )
    usage.add(response.get("usage"))
    return output_text(response)


def converse(
    scenario: dict, balu: Agent, client: Client, sim_model: str, result: Result | None = None
) -> Result:
    """Play one scenario: the opening, then Balu and the simulated user in turn."""
    result = result or Result(scenario)
    history: list = []
    message = scenario["opening"]
    for turn in range(scenario["turns"]):
        history.append({"role": "user", "content": message})
        result.transcript.append(("Mensch", message))
        answer = balu.answer(history, client)
        history.extend(answer.output)
        result.balu_usage.add(answer.usage)
        result.transcript.append(("Balu", answer.text))
        result.turn_seconds.append(answer.seconds)
        if turn == scenario["turns"] - 1:
            break
        message = simulated_user(
            scenario["persona"], result.text(), sim_model, client, result.sim_usage
        )
        if not message or END in message:
            break
    return result


def play(
    scenario: dict,
    general: list[str],
    balu: Agent,
    client: Client,
    sim_model: str,
    grader_model: str,
) -> Result:
    """Play and grade one scenario. An error marks every criterion as not met."""
    result = Result(scenario)
    try:
        converse(scenario, balu, client, sim_model, result)
        result.grades = grade(
            scenario, general, result.text(), grader_model, client, result.grader_usage
        )
    except Exception as error:  # report the error and go on with the next scenario
        result.error = f"{type(error).__name__}: {error}"[:300]
        result.grades = {cid: (False, "error") for cid in criteria(scenario, general)}
    return result
