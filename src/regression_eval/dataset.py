"""Load versioned golden datasets."""

from __future__ import annotations

import json
from pathlib import Path

from regression_eval.models import GoldenDataset


def load_golden_dataset(path: Path) -> GoldenDataset:
    raw = json.loads(path.read_text(encoding="utf-8"))
    dataset = GoldenDataset.model_validate(raw)
    ids = [case.id for case in dataset.cases]
    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate case ids in {path}")
    return dataset
