"""HTML diff report for a single eval run."""

from __future__ import annotations

from pathlib import Path

from regression_eval.models import RunDiff, RunSummary


def write_html_report(
    path: Path,
    current: RunSummary,
    diff: RunDiff,
    history: list[RunSummary],
) -> Path:
    """Write run metadata, scorecard, regression table, and trend chart.

    Phase 4: generate a self-contained HTML file.
    """
    raise NotImplementedError("Phase 4: implement write_html_report")
