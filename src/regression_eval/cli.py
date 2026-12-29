"""Command-line entrypoint for local runs and CI."""

from __future__ import annotations

import argparse
import sys

from regression_eval.dataset import load_golden_dataset
from regression_eval.prompts import load_prompt
from regression_eval.settings import Settings, load_thresholds


def cmd_inspect(settings: Settings) -> int:
    prompt = load_prompt(settings.prompt_path)
    dataset = load_golden_dataset(settings.golden_dataset_path)
    thresholds = load_thresholds(settings.thresholds_path)

    print(f"prompt:   {prompt.version_id}  model={prompt.model}")
    print(f"dataset:  {dataset.version_id}  cases={len(dataset.cases)}")
    print(
        "gates:    "
        f"warn={thresholds.warning_pass_rate_delta:.0%}  "
        f"critical={thresholds.critical_pass_rate_delta:.0%}  "
        f"drift_window={thresholds.drift_window_runs}"
    )
    return 0


def cmd_eval(_: Settings) -> int:
    print("eval is not implemented yet. Start with Phase 1 in README.md.", file=sys.stderr)
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mrd", description="Model regression detection")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inspect", help="Load prompt, dataset, and thresholds")
    sub.add_parser("eval", help="Run the eval pipeline")
    args = parser.parse_args(argv)

    settings = Settings()
    if args.command == "inspect":
        return cmd_inspect(settings)
    if args.command == "eval":
        return cmd_eval(settings)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
