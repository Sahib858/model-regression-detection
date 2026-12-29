"""Multi-dimensional scoring: category match, summary judge, latency, tokens."""

from __future__ import annotations

from regression_eval.models import CaseScore, ClassifierOutput, GoldenCase, Thresholds


def score_category(expected: str, actual: str) -> bool:
    return expected == actual


async def judge_summary(
    email: str,
    expected_summary: str,
    actual_summary: str,
) -> int:
    """LLM-as-judge score from 1 to 5.

    Phase 3: implement the judge prompt and parse a single integer.
    """
    raise NotImplementedError("Phase 3: implement judge_summary")


def case_passed(score: CaseScore, thresholds: Thresholds) -> bool:
    if not score.category_match:
        return False
    if score.summary_score is None:
        return False
    return score.summary_score >= thresholds.min_summary_score


def score_case(
    case: GoldenCase,
    output: ClassifierOutput,
    *,
    latency_ms: float,
    prompt_tokens: int,
    completion_tokens: int,
    summary_score: int,
    thresholds: Thresholds,
) -> CaseScore:
    category_match = score_category(case.expected_category, output.category)
    draft = CaseScore(
        case_id=case.id,
        category_match=category_match,
        summary_score=summary_score,
        latency_ms=latency_ms,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        passed=False,
        raw_output=output,
    )
    return draft.model_copy(update={"passed": case_passed(draft, thresholds)})
