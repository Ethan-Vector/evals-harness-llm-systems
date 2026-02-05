# evals-harness-llm-systems

A **vendor-agnostic evaluation harness** for LLM systems (RAG + tool use):
- Golden sets + regression testing
- Retrieval and generation metrics
- Optional LLM-as-judge scoring (with safeguards)
- CI-friendly JSON reports

This repo is built around one idea: **evaluation is the operating system**.
You cannot ship reliable LLM features without measurable baselines and automated regressions.

## What you get

- `datasets/` — a starter golden set (RAG-style) in JSONL
- `src/evals_harness/runner.py` — run scenarios, collect traces, emit reports
- `src/evals_harness/metrics/` — simple retrieval + answer quality metrics
- `src/evals_harness/judges/` — optional judge interface (mock by default)
- `src/evals_harness/reporting.py` — JSON report + pretty console summary
- `examples/` — runnable demos (no API keys)
- `tests/` — unit tests

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
pip install -e ".[dev]"
```

Run the starter golden set with the mock system:

```bash
evals-harness run datasets/golden_set.jsonl --system mock --out out/report.json
```

Print a console summary:

```bash
evals-harness summarize out/report.json
```

## Dataset format (JSONL)

Each line is one scenario:

```json
{
  "id": "rag_001",
  "query": "What is a latency budget?",
  "reference_answer": "A latency budget is...",
  "documents": [{"id":"d1","text":"..."}],
  "expected_citations": ["d1"],
  "expected_tool_calls": []
}
```

## How to plug in your real system

Implement a `SystemUnderTest` adapter:
- `answer(query, documents) -> AnswerOutput`
- Optionally emit tool calls / citations / trace fields

See `src/evals_harness/systems/`.

## License

MIT — see [LICENSE](LICENSE).
