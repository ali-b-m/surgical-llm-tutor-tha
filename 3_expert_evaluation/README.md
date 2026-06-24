# Part 3 — Expert evaluation (blinded ratings)

> Related parts: the evaluation question set is in [`../1_question_catalog/`](../1_question_catalog/)
> and the tutoring system code is in [`../2_ai_instructor_code/`](../2_ai_instructor_code/).

Ratings from the blinded expert study: **5 senior THA surgeons × 3 answer sources
× 60 questions = 900 ratings** (180 rows per rater file).

## Files
- `Expert1_responses.csv` … `Expert5_responses.csv` — one file per rater.
  Rater identities have been **anonymized** (real names removed).

## Columns
| column | meaning |
|---|---|
| `participant` | anonymized rater id (`Expert1`…`Expert5`) |
| `qnum` | question number, 1–60 (see [`../1_question_catalog/`](../1_question_catalog/)) |
| `answer_id` | which blinded answer (`A`/`B`/`C`) — the stable identity of the answer source |
| `display_position` | order the answer was shown to this rater (1–3, randomized per rater) |
| `accuracy`, `relevance`, `comprehensiveness`, `clarity`, `trust` | 5-point Likert ratings (QUEST-adapted) |
| `timestamp` | ISO timestamp the rating was submitted |

## De-blinding the answer source
`answer_id` (`A`/`B`/`C`) maps to the question-catalog answer suffix (`a`/`b`/`c`).
Each label corresponds to a fixed answer source across **all** questions, per
`deblinding_key.csv`:

| label | source |
|---|---|
| `A` / `a` | **Expert Reference** (consensus expert answer) |
| `B` / `b` | **Our System** (proposed LLM-based tutoring system) |
| `C` / `c` | **Baseline LLM** (general-purpose GPT-4.1) |

`display_position` is the (randomized, per-rater) order in which the answer was
shown, so it is independent of the source identity above.
