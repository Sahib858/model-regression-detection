"""Diff the current eval run against the previous baseline."""

from __future__ import annotations

from regression_eval.models import RunDiff, RunSummary, Thresholds


def diff_runs(
    current: RunSummary,
    baseline: RunSummary | None,
    thresholds: Thresholds,
) -> RunDiff:
    """Compare pass rate, per-category accuracy, regressions, and improvements.

    Phase 3: implement the comparison and threshold gates.
    """
    raise NotImplementedError("Phase 3: implement diff_runs")
