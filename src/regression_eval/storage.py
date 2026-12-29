"""SQLite persistence for eval runs and per-case scores."""

from __future__ import annotations

from pathlib import Path

from regression_eval.models import RunSummary


def init_db(path: Path) -> None:
    """Create tables if they do not exist.

    Phase 3: store run metadata and per-case scores.
    """
    raise NotImplementedError("Phase 3: implement init_db")


def save_run(path: Path, summary: RunSummary) -> None:
    raise NotImplementedError("Phase 3: implement save_run")


def load_latest_run(path: Path) -> RunSummary | None:
    raise NotImplementedError("Phase 3: implement load_latest_run")


def load_recent_runs(path: Path, limit: int) -> list[RunSummary]:
    raise NotImplementedError("Phase 4: implement load_recent_runs")
