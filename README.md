# Situational Context Embedding and Knowledge-Based Grounding for LLMs in Surgical Training Assistance

Artifacts accompanying the MICCAI 2026 paper — a proof-of-concept **LLM-based
tutoring system for Total Hip Arthroplasty (THA) simulator training** that grounds
its answers in (i) simulator-derived situational context (processed
deterministically into clinical descriptions) and (ii) curated domain knowledge
retrieved through a hierarchical RAG pipeline with calibrated abstention.

> Research / educational proof-of-concept. **Not a medical device.** Do not use for
> clinical decision-making or patient care.

## Repository contents

This repository is organized as the **three stages of the study**, each
self-contained with its own README:

| Part | Folder | What it is |
|---|---|---|
| **1 — Question catalog** | [`1_question_catalog/`](1_question_catalog/) | The expert-defined evaluation set: **60 THA questions** across 3 categories (pre-operative / process-related / situational), with the **three answer sets** (Expert Reference, Our System, Baseline LLM) and the simulator screenshots. |
| **2 — AI Instructor code** | [`2_ai_instructor_code/`](2_ai_instructor_code/) | The tutoring system: deterministic scene grounding, clinical verbalization, query clarification, and RAG with evidence-first abstention (Flask service). |
| **3 — Expert evaluation** | [`3_expert_evaluation/`](3_expert_evaluation/) | The blinded expert study results: anonymized per-rater Likert ratings (5 senior THA surgeons × 3 sources × 60 questions = 900 ratings) and the answer-source de-blinding key. |

The answer-source labeling is consistent across Parts 1 and 3:
**`a/A` = Expert Reference, `b/B` = Our System, `c/C` = Baseline LLM**
(see [`3_expert_evaluation/deblinding_key.csv`](3_expert_evaluation/deblinding_key.csv)).

## Citation

> Bahari Malayeri, A., Seibold, M., Öttl, F., Cavalcanti, N., Gerth, T., Lekar, R.,
> Hoch, A., Zingg, P., Fürnstahl, P. *Situational context embedding and
> knowledge-based grounding for LLMs in surgical training assistance.* MICCAI 2026.

```bibtex
@inproceedings{baharimalayeri2026situational,
  title     = {Situational context embedding and knowledge-based grounding for LLMs in surgical training assistance},
  author    = {Bahari Malayeri, Ali and Seibold, Matthias and {\"O}ttl, Felix and Cavalcanti, Nicola and Gerth, Tatiana and Lekar, Roni and Hoch, Armando and Zingg, Patrick and F{\"u}rnstahl, Philipp},
  booktitle = {Medical Image Computing and Computer Assisted Intervention -- MICCAI 2026},
  year      = {2026},
  publisher = {Springer Nature Switzerland}
  % TODO: add volume / pages / DOI from the published proceedings
}
```

## License

- **Code** (`2_ai_instructor_code/`): **MIT** — see [`LICENSE`](LICENSE).
- **Data** (`1_question_catalog/`, `3_expert_evaluation/`): **CC BY 4.0** — see the
  `LICENSE` file in each data folder.
- The third-party **THA textbook content** (Tier-3 corpus) is copyrighted and is
  **not** included or relicensed here (see
  [`2_ai_instructor_code/knowledge/TIER3_SOURCES.md`](2_ai_instructor_code/knowledge/TIER3_SOURCES.md)).

This repository is released for **research and educational purposes only**. The
system is a proof-of-concept and is **not a medical device**; it must not be used
for clinical decision-making or patient care.
