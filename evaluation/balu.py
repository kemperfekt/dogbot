"""The Balu under test: system prompt (#15) with the whole knowledge base in context (ADR-009).

Replaced by the agent core (#16) once it exists; the interface stays `answer(history)`.
"""

import hashlib
from dataclasses import dataclass, field
from functools import cached_property

from dogbot import prompt as balu_prompt

from . import knowledge
from .cost import Usage
from .openai_api import Client, output_text


@dataclass
class Balu:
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

    def answer(self, history: list, client: Client, usage: Usage) -> tuple[str, float]:
        """One answer to the conversation so far; extends `history`; returns text and seconds."""
        response, seconds = client(
            {
                "model": self.model,
                "instructions": self.instructions,
                "input": history,
                "reasoning": {"effort": self.reasoning},
                "store": False,
                "include": ["reasoning.encrypted_content"],
                "prompt_cache_key": f"evaluation-{self.prompt_version}",
            }
        )
        usage.add(response.get("usage"))
        history.extend(response.get("output", []))
        return output_text(response), seconds
