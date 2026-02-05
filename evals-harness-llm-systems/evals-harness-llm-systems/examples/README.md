# Examples

Run the golden set:

```bash
evals-harness run datasets/golden_set.jsonl --system mock --out out/report.json
```

Run with the deterministic mock judge:

```bash
evals-harness run datasets/golden_set.jsonl --system mock --judge mock --out out/report_with_judge.json
```
