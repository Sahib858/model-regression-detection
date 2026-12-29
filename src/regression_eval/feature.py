"""Customer support email classifier. This is the LLM feature under test."""

from __future__ import annotations

from regression_eval.models import ClassifierOutput, PromptConfig


async def classify_email(email_text: str, prompt: PromptConfig) -> ClassifierOutput:
    """Classify one email and return a category plus a one-sentence summary.

    Phase 1: call the OpenAI API with `prompt.system_prompt` and few-shot
    examples, then parse the JSON into ClassifierOutput.
    """
    raise NotImplementedError("Phase 1: implement classify_email")
