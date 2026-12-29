# Golden dataset

This directory holds human-verified ground truth. Do not generate cases with an LLM.

## File contract

Each dataset file is versioned (`v1.json`, `v2.json`, ...). Bump the version when the eval bar changes: new cases, relabeled cases, or a changed expected summary.

Every case needs:

| Field | Meaning |
| --- | --- |
| `id` | Stable identifier. Never reuse an id for a different email. |
| `input` | The raw customer email. |
| `expected_category` | One of `billing`, `technical`, `account`, `general`. |
| `expected_summary` | Ideal one-sentence summary. |
| `expected_difficulty` | `easy`, `medium`, or `hard`. |
| `notes` | Why this case exists. Required for edge cases. |

## How to add a case

1. Write the email yourself. Make it look like a real support ticket.
2. Label category and summary without looking at model output.
3. Append the object to the current dataset file.
4. If you changed labels on existing cases, bump the dataset version.

## Target size

Phase 2 is 50–100 cases. The current file only has format examples so the loaders can be tested. Expand it by hand, including:

- ambiguous emails that could be two categories
- very short emails
- typos
- mixed-language emails
- sarcastic emails

When a production failure shows up, add that email as a new case. That is how the eval bar should grow.
