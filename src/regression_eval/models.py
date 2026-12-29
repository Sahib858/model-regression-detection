"""Typed contracts shared by the feature under test and the eval pipeline."""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


Category = Literal["billing", "technical", "account", "general"]
Difficulty = Literal["easy", "medium", "hard"]
RunStatus = Literal["pass", "warn", "fail"]


class FewShotExample(BaseModel):
    email: str
    category: Category
    summary: str


class PromptConfig(BaseModel):
    """Versioned prompt the eval pipeline runs against."""

    version_id: str
    timestamp: datetime
    model: str
    system_prompt: str
    few_shot_examples: list[FewShotExample] = Field(default_factory=list)


class ClassifierOutput(BaseModel):
    """Structured output of the customer-support email classifier."""

    category: Category
    summary: str = Field(min_length=1)


class GoldenCase(BaseModel):
    id: str
    input: str
    expected_category: Category
    expected_summary: str
    expected_difficulty: Difficulty
    notes: str


class GoldenDataset(BaseModel):
    version_id: str
    created_at: datetime
    cases: list[GoldenCase]


class CaseScore(BaseModel):
    case_id: str
    category_match: bool
    summary_score: int | None = Field(default=None, ge=1, le=5)
    latency_ms: float
    prompt_tokens: int
    completion_tokens: int
    passed: bool
    raw_output: ClassifierOutput | None = None
    error: str | None = None


class RunSummary(BaseModel):
    run_id: str
    prompt_version: str
    dataset_version: str
    model: str
    started_at: datetime
    pass_rate: float
    mean_summary_score: float | None = None
    mean_latency_ms: float
    mean_tokens: float
    status: RunStatus
    scores: list[CaseScore]


class CaseFlip(BaseModel):
    case_id: str
    previous_passed: bool
    current_passed: bool
    previous_output: ClassifierOutput | None = None
    current_output: ClassifierOutput | None = None


class RunDiff(BaseModel):
    baseline_run_id: str | None
    current_run_id: str
    pass_rate_delta: float
    per_category_delta: dict[str, float]
    regressions: list[CaseFlip]
    improvements: list[CaseFlip]
    status: RunStatus
    slow_drift: bool = False


class Thresholds(BaseModel):
    warning_pass_rate_delta: float = 0.03
    critical_pass_rate_delta: float = 0.08
    min_summary_score: int = 3
    drift_window_runs: int = 7
    drift_pass_rate_floor: float = 0.90
    max_p95_latency_ms: float = 8000
    max_mean_tokens: float = 800
