"""Slow-drift detection over a rolling window of eval runs."""

from __future__ import annotations

from regression_eval.models import RunSummary, Thresholds


def detect_slow_drift(history: list[RunSummary], thresholds: Thresholds) -> bool:
    """Return True when the moving average drops below the floor.

    Phase 4: this is separate from per-run diffs so gradual decay still alerts.
    """
    raise NotImplementedError("Phase 4: implement detect_slow_drift")
