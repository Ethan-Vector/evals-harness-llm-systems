from evals_harness.metrics.answer_quality import basic_overlap_score
from evals_harness.metrics.citations import citation_coverage
from evals_harness.metrics.tools import tool_call_match


def test_overlap_score():
    m = basic_overlap_score("latency budget", "latency budget is a target")
    assert 0.0 <= m["overlap"] <= 1.0


def test_citation_coverage():
    m = citation_coverage(["d1"], ["d1", "d2"])
    assert m["citation_recall"] == 0.5


def test_tool_call_match():
    got = [{"tool": "math.mul", "arguments": {"a": 6, "b": 7}}]
    exp = [{"tool": "math.mul", "arguments": {"a": 6, "b": 7}}]
    m = tool_call_match(got, exp)
    assert m["tool_call_recall"] == 1.0
