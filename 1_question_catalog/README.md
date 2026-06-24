# Part 1 — Question catalog & answers

> Related parts: the tutoring system code is in [`../2_ai_instructor_code/`](../2_ai_instructor_code/)
> and the blinded expert ratings are in [`../3_expert_evaluation/`](../3_expert_evaluation/).

The expert-defined evaluation catalog: **60 THA questions**, equally split across
three categories — **pre-operative**, **process-related**, and **situational**
(simulator) — each with three answers that were rated in the blinded study.

## Files
- `questions_answers.xlsx` — columns: `qid`, `question`, `model_answer`.
  `qid` is `Q<n><label>` where `<n>` is the question number (1–60) and `<label>`
  is the answer source: **`a` = Expert Reference**, **`b` = Our System**,
  **`c` = Baseline LLM** (general-purpose GPT-4.1). Same mapping as the ratings'
  `answer_id` A/B/C — see [`../3_expert_evaluation/deblinding_key.csv`](../3_expert_evaluation/deblinding_key.csv).
  Question categories by number: **1–20 pre-operative, 21–40 process-related,
  41–60 situational**.
- `images/` — simulator screenshots shown for the **situational** questions
  (near and far views), named `<qnum><A|B>.png`.

> The catalog includes the **Consensus Expert Reference answers** authored by the
> clinical team, released as promised in the paper.
