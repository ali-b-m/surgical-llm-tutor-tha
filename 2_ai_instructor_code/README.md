# Part 2 — AI Instructor (tutoring system code)

The LLM-based tutoring service. It grounds answers in (i) **simulator-derived
situational context** processed deterministically into anatomically meaningful
clinical descriptions, and (ii) **curated domain knowledge** retrieved through a
hierarchical RAG pipeline with **calibrated abstention** when evidence is
insufficient.

> Research / educational proof-of-concept. **Not a medical device.**

> Related parts: the evaluation question set is in [`../1_question_catalog/`](../1_question_catalog/)
> and the blinded expert ratings are in [`../3_expert_evaluation/`](../3_expert_evaluation/).

## Architecture

```
Simulator ──(state snapshot + user question)──> Tutoring service ──> answer
                                   │
   ┌───────────────────────────────┼─────────────────────────────────────┐
   │ 1. Scene grounding (JSONAnalyser.py)   : deterministic per-phase      │
   │    position/orientation error vs. target (no LLM arithmetic)          │
   │ 2. Clinical verbalization (promptEngine.py): error -> Tier-1 scene    │
   │    description in clinical terminology (proximal/distal, etc.)        │
   │ 3. Query clarification (QuestionCleaner.py): gpt-4o reformulation      │
   │ 4. Knowledge retrieval + response (VectorBaseLLM.py): FAISS RAG with   │
   │    lvl1 (Tier-2 sim guidance) -> lvl2 (Tier-3 textbooks) back-off,     │
   │    evidence-first prompting, abstention ("Failed") when unsupported.   │
   └───────────────────────────────────────────────────────────────────────┘
```

Five THA phases are supported: Femoral Head Resection, Reaming, Cup Insertion,
Broaching, Stem Insertion. Models: `gpt-4.1` (response generator, temperature 0)
and `gpt-4o` (query clarification). The architecture is LLM-agnostic; swap the
client in `VectorBaseLLM.py` / `QuestionCleaner.py` to use other providers.

## Folder layout

```
2_ai_instructor_code/
├── main2.py                  # Flask service: POST /submit  (entry point)
├── JSONAnalyser.py           # deterministic per-phase scene grounding
├── promptEngine.py           # clinical verbalization (Tier-1 scene description)
├── QuestionCleaner.py        # query clarification (gpt-4o)
├── VectorBaseLLM.py          # RAG retrieval + grounded response (gpt-4.1)
├── Database2VectorBase.py    # build FAISS indices (lvl1 / lvl2)
├── PDFtoText.py, MergeTexts.py   # corpus preprocessing helpers
├── Hand_Crafted_Guideline/   # Tier-2 simulator guidance (our own; included)
├── knowledge/TIER3_SOURCES.md# how to reconstruct the copyrighted Tier-3 corpus
├── examples/example_submission.json  # sample simulator-state payload
├── requirements.txt
└── .env.example
```

## Setup

```bash
cd 2_ai_instructor_code
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # then put your OpenAI key in .env
```

`.env`:
```
OPENAI_API_KEY=sk-...
```

## Build the knowledge indices

```bash
python Database2VectorBase.py
```
- **lvl1 (Tier-2)** builds from the included `Hand_Crafted_Guideline/` — works out of the box.
- **lvl2 (Tier-3)** needs the **copyrighted THA textbooks**, which are **not**
  distributed here. See [`knowledge/TIER3_SOURCES.md`](knowledge/TIER3_SOURCES.md)
  to reconstruct it. Without lvl2, the system still runs and simply abstains when
  no Tier-2 evidence is found.

## Run the tutoring service

```bash
python main2.py            # serves http://127.0.0.1:5000
```

Send a simulator-state snapshot (see `examples/example_submission.json`) to
`POST /submit`. The `Phase` field routes to the correct handler; the response is
the grounded tutoring answer.

```bash
curl -X POST http://127.0.0.1:5000/submit \
     -H "Content-Type: application/json" \
     --data @examples/example_submission.json
```

> Note: by default `main2.py` writes incoming payloads to a local `received_data2/`
> folder for debugging. Disable or point this elsewhere for any non-local use.
