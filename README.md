# Model Regression Detection System

This pipeline treats prompt and model changes like code changes. Whenever a prompt, model, or golden-dataset file changes, it runs a customer-support email classifier against a human-labeled dataset, scores the outputs, diffs the run against the previous baseline, and alerts on regressions before those outputs reach users.

The feature under test is intentionally small: given an email, return a category (`billing`, `technical`, `account`, `general`) and a one-sentence summary. The system around that feature is the product. It exists so a prompt edit cannot ship on vibes.

## Current status

The repo is scaffolded. Contracts, loaders, CI inspect, and Docker packaging are in place. The eval path is not implemented yet.

| Phase | Work | Status |
| --- | --- | --- |
| 1 | Classifier, versioned prompts, Pydantic contracts | Contracts and prompt loader done. `classify_email` is a stub. |
| 2 | Hand-labeled golden dataset, 50–100 cases | Schema and 4 format examples in `data/golden/v1.json`. Expand by hand. |
| 3 | Async runner, multi-dimensional scoring, run diffs, thresholds | Module stubs in `runner.py`, `scoring.py`, `compare.py`, `storage.py`. |
| 4 | HTML report, Slack alerts, slow-drift detection | Module stubs in `report.py`, `slack.py`, `drift.py`. |
| 5 | GitHub Action on prompt PRs, Docker, merge gate | Workflow currently inspects and tests. Full eval gate is still TODO. |
| 6 | Walkthrough and write-up | After the pipeline runs end to end. |

## Setup

Python 3.11 or newer.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
copy .env.example .env
```

Fill in `OPENAI_API_KEY` in `.env`. `SLACK_WEBHOOK_URL` is optional for local runs.

Confirm the contracts load:

```bash
mrd inspect
pytest -q
```

## Layout

```
prompts/                 Versioned prompt YAML. This is the code CI evaluates.
data/golden/             Human-labeled cases. Version the file when the bar changes.
config/thresholds.yaml   Warning, critical, and drift gates.
src/regression_eval/     Feature under test and eval pipeline.
reports/                 Generated HTML diffs. Not committed.
.github/workflows/       PR eval workflow.
```

## Adding golden cases

Read `data/golden/README.md`. Write the email and labels yourself. Do not generate the golden set with a model. If a live failure appears, add that email as a new case with a stable id and a note explaining why it matters.

## Adjusting thresholds

Edit `config/thresholds.yaml`.

- `warning_pass_rate_delta`: default `0.03`. A 3-point drop versus the previous run is a warning.
- `critical_pass_rate_delta`: default `0.08`. An 8-point drop fails the gate.
- `min_summary_score`: a case passes only if the category matches and the judge score is at least this value.
- `drift_window_runs` and `drift_pass_rate_floor`: catch slow decay that no single run would flag.

## Architecture decisions

**Prompts are versioned files, not strings in application code.** CI can trigger on `prompts/**` the same way it triggers on source. A prompt change gets a diff, a review, and a run id.

**The golden dataset is hand-labeled.** Eval quality cannot exceed label quality. Format examples exist so loaders can be tested. The real set has to be written and expanded from failures.

**Scoring is multi-dimensional.** Category match is necessary and not sufficient. Summary quality, latency, and token usage are stored per case so a "same category, worse summary" change still shows up.

**Diffs are the unit of judgment.** Absolute scores drift with dataset size and judge variance. The gate compares this run to the previous run: pass-rate delta, per-category delta, cases that flipped from pass to fail, and cases that flipped from fail to pass.

**Slow drift is a separate signal.** A 1-point drop on seven consecutive runs can miss every per-run threshold and still be a real regression. The rolling window exists for that case.

**Storage is SQLite plus JSON.** The dataset and prompts stay git-friendly. Run history lives in a local database so CI and a laptop use the same comparison logic without extra infrastructure.

**Slack is the alert channel.** The message carries status and headline numbers. The HTML report carries the case-level old vs new outputs.

## Docker

```bash
docker build -t model-regression-detection .
docker run --rm -e OPENAI_API_KEY -e SLACK_WEBHOOK_URL model-regression-detection inspect
```

The image packages the runner, golden dataset, prompts, and reporting layer. Thresholds can be overridden by mounting a different `config/thresholds.yaml` or by changing the file before build.

## CI

`.github/workflows/eval.yml` runs on pull requests that touch prompts, the golden dataset, thresholds, or pipeline code. Today it installs the package, runs unit tests, and inspects contracts. Phase 5 replaces that with a full eval, a PR comment, and a merge block on critical regressions.

Add `OPENAI_API_KEY` and `SLACK_WEBHOOK_URL` as repository secrets before enabling the live eval job.
