"""Slack incoming-webhook alerts."""

from __future__ import annotations

from regression_eval.models import RunDiff, RunSummary


async def send_slack_alert(
    webhook_url: str,
    current: RunSummary,
    diff: RunDiff,
    report_url: str | None = None,
) -> None:
    """Post pass/warn/fail status and headline numbers.

    Phase 4: skip quietly when webhook_url is empty.
    """
    raise NotImplementedError("Phase 4: implement send_slack_alert")
