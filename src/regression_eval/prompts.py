"""Load versioned prompt YAML files."""

from __future__ import annotations

from pathlib import Path

import yaml

from regression_eval.models import PromptConfig


def load_prompt(path: Path) -> PromptConfig:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    return PromptConfig.model_validate(raw)
