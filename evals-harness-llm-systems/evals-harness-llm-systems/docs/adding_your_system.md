# Plug in your real system

Implement `SystemUnderTest` in `src/evals_harness/systems/your_system.py`.

- Input: `Scenario` (query + documents + expectations)
- Output: `AnswerOutput` (answer + citations + tool calls + trace)

Then add it to `get_system()` in `runner.py`.

Keep it deterministic where you can:
- Record retrieval results
- Capture citations
- Emit tool calls
