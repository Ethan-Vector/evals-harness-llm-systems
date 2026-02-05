# Design

This eval harness is meant to be **boring** and **CI-friendly**:

- Datasets are JSONL (easy diffs, easy versioning).
- Metrics are deterministic by default (overlap, citation recall, tool-call recall).
- Judge scoring is optional and pluggable.
- Reports are JSON with aggregates and per-case results.

## Recommended workflow

1. Start with deterministic metrics and a small golden set.
2. Add cases whenever you fix a production bug (regression prevention).
3. Gate merges on minimum thresholds.
4. Only then add a judge if you need nuance.
