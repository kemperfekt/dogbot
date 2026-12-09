"""Token usage and cost per model."""

from dataclasses import dataclass

# USD per 1M tokens (input, cached input, output), standard tier, short context,
# from developers.openai.com/api/docs/pricing on 2026-12-08. Update with the date.
PRICES = {
    "gpt-5.4-mini": (0.75, 0.075, 4.50),
    "gpt-6.2-sol": (2.00, 0.10, 10.00),
}


@dataclass
class Usage:
    input: int = 0
    cached: int = 0
    output: int = 0
    calls: int = 0

    def add(self, usage: dict | None) -> None:
        usage = usage or {}
        self.calls += 1
        self.input += usage.get("input_tokens", 0)
        self.cached += (usage.get("input_tokens_details") or {}).get("cached_tokens", 0)
        self.output += usage.get("output_tokens", 0)

    def cost(self, model: str) -> float | None:
        """Cost in USD, or None if the model has no price in `PRICES`."""
        if model not in PRICES:
            return None
        price_in, price_cached, price_out = PRICES[model]
        uncached = self.input - self.cached
        return (uncached * price_in + self.cached * price_cached + self.output * price_out) / 1e6
