from evals_harness.runner import run


def test_run_smoke(tmp_path):
    out = tmp_path / "report.json"
    report = run(
        dataset_path="datasets/golden_set.jsonl",
        system_name="mock",
        judge_name="none",
        out_path=str(out),
        min_overlap=0.1,
        min_citation_recall=0.0,
        min_tool_recall=0.0,
    )
    assert report.total >= 1
    assert out.exists()
