"""Agent core (story 2.3, #16): one model call per message with the conversation history.

The model leads the conversation (ADR-002): no state machine, no planner, and no
conversation state apart from the history, which the caller owns and sends with every
message. Balu's instructions are the system prompt (#15) followed by the whole knowledge
base (ADR-009). The call uses the OpenAI Responses API (ADR-008): `store` is off, so
OpenAI keeps no conversation, and the reasoning of earlier turns travels encrypted in
the history.
"""

import hashlib
from dataclasses import dataclass, field
from functools import cached_property

from . import knowledge
from . import prompt as balu_prompt
from .openai_api import Client, create_response, output_text


@dataclass(frozen=True)
class Answer:
    text: str
    output: list  # items to append to the history: reasoning and Balu's message
    usage: dict
    seconds: float


@dataclass
class Agent:
    model: str = "gpt-5.4-mini"
    reasoning: str = "low"
    prompt: str = field(default_factory=balu_prompt.system_prompt)
    prompt_name: str = balu_prompt.NAME

    @cached_property
    def instructions(self) -> str:
        # Knowledge last but stable: the whole text is one cacheable prefix.
        return f"{self.prompt}\n\n# Wissensbasis\n\n{knowledge.full_text()}"

    @property
    def prompt_version(self) -> str:
        digest = hashlib.sha256(self.instructions.encode("utf-8")).hexdigest()[:8]
        return f"{self.prompt_name}@{digest}"

    def answer(self, history: list, client: Client = create_response) -> Answer:
        """Balu's answer to the conversation so far; `history` ends with the user's message."""
        response, seconds = client(
            {
                "model": self.model,
                "instructions": self.instructions,
                "input": history,
                "reasoning": {"effort": self.reasoning},
                "store": False,
                "include": ["reasoning.encrypted_content"],
                "prompt_cache_key": f"balu-{self.prompt_version}",
            }
        )
        return Answer(
            text=output_text(response),
            output=response.get("output", []),
            usage=response.get("usage") or {},
            seconds=seconds,
        )
