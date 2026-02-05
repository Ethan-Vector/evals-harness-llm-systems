from evals_harness.runner import load_dataset


def test_load_dataset():
    ds = load_dataset("datasets/golden_set.jsonl")
    assert len(ds) >= 2
    assert ds[0].id.startswith(("rag_", "tool_"))
