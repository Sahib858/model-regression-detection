"""Runtime settings loaded from environment variables and YAML."""

from __future__ import annotations

from pathlib import Path

import yaml
from pydantic_settings import BaseSettings, SettingsConfigDict

from regression_eval.models import Thresholds


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_judge_model: str = "gpt-4o-mini"
    slack_webhook_url: str = ""
    prompt_path: Path = Path("prompts/v1.yaml")
    golden_dataset_path: Path = Path("data/golden/v1.json")
    thresholds_path: Path = Path("config/thresholds.yaml")
    eval_db_path: Path = Path("data/eval.db")
    reports_dir: Path = Path("reports")


def load_thresholds(path: Path) -> Thresholds:
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return Thresholds.model_validate(raw)
