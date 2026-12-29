from pathlib import Path

from regression_eval.dataset import load_golden_dataset
from regression_eval.prompts import load_prompt
from regression_eval.settings import load_thresholds


ROOT = Path(__file__).resolve().parents[1]


def test_load_prompt() -> None:
    prompt = load_prompt(ROOT / "prompts" / "v1.yaml")
    assert prompt.version_id == "v1"
    assert prompt.few_shot_examples


def test_load_golden_dataset() -> None:
    dataset = load_golden_dataset(ROOT / "data" / "golden" / "v1.json")
    assert dataset.version_id == "v1"
    assert len(dataset.cases) >= 4
    assert {case.expected_category for case in dataset.cases} == {
        "billing",
        "technical",
        "account",
        "general",
    }


def test_load_thresholds() -> None:
    thresholds = load_thresholds(ROOT / "config" / "thresholds.yaml")
    assert thresholds.warning_pass_rate_delta == 0.03
    assert thresholds.critical_pass_rate_delta == 0.08
