"""Run every golden case through the feature under test."""

from __future__ import annotations

from regression_eval.models import CaseScore, GoldenDataset, PromptConfig


async def run_eval(
    prompt: PromptConfig,
    dataset: GoldenDataset,
    *,
    concurrency: int = 5,
) -> list[CaseScore]:
    """Execute the golden dataset against `prompt`.

    Phase 3: async batching, latency, token usage, and raw outputs.
    """
    raise NotImplementedError("Phase 3: implement run_eval")
