from __future__ import annotations

import time
from pathlib import Path
from typing import Optional

import orjson

from .judges import Judge, MockJudge
from .metrics import basic_overlap_score, citation_coverage, tool_call_match
from .schemas import AnswerOutput, CaseResult, RunReport, Scenario
from .systems import MockSystem, SystemUnderTest
from .utils import ms_since, now_iso


def load_dataset(path: str) -> list[Scenario]:
    p = Path(path)
    rows = []
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rows.append(Scenario.model_validate(orjson.loads(line)))
    return rows


def get_system(name: str) -> SystemUnderTest:
    if name == "mock":
        return MockSystem()
    raise ValueError(f"Unknown system: {name}")


def get_judge(name: str) -> Optional[Judge]:
    if name == "none":
        return None
    if name == "mock":
        return MockJudge()
    raise ValueError(f"Unknown judge: {name}")


def evaluate_case(scenario: Scenario, output: AnswerOutput, judge: Optional[Judge]) -> dict:
    metrics = {}
    metrics.update(basic_overlap_score(output.answer, scenario.reference_answer))
    metrics.update(citation_coverage(output.citations, scenario.expected_citations))
    metrics.update(tool_call_match(
        [tc.model_dump() for tc in output.tool_calls],
        [tc.model_dump() for tc in scenario.expected_tool_calls],
    ))
    if judge:
        metrics.update(judge.score(scenario, output))
    return metrics


def pass_fail(metrics: dict, min_overlap: float, min_citation_recall: float, min_tool_recall: float) -> bool:
    return (
        metrics.get("overlap", 0.0) >= min_overlap
        and metrics.get("citation_recall", 0.0) >= min_citation_recall
        and metrics.get("tool_call_recall", 0.0) >= min_tool_recall
    )


def run(
    dataset_path: str,
    system_name: str = "mock",
    judge_name: str = "none",
    out_path: str = "out/report.json",
    min_overlap: float = 0.55,
    min_citation_recall: float = 0.5,
    min_tool_recall: float = 1.0,
) -> RunReport:
    t0 = time.time()
    started_at = now_iso()

    scenarios = load_dataset(dataset_path)
    system = get_system(system_name)
    judge = get_judge(judge_name)

    results = []
    passed = 0

    for s in scenarios:
        errors = []
        output: Optional[AnswerOutput] = None
        metrics = {}
        try:
            output = system.answer(s)
            metrics = evaluate_case(s, output, judge)
            ok = pass_fail(metrics, min_overlap, min_citation_recall, min_tool_recall)
        except Exception as e:
            ok = False
            errors.append(str(e))

        if ok:
            passed += 1

        results.append(CaseResult(id=s.id, ok=ok, metrics=metrics, errors=errors, output=output))

    report = RunReport(
        total=len(scenarios),
        passed=passed,
        failed=len(scenarios) - passed,
        results=results,
        aggregates={
            "avg_overlap": sum(r.metrics.get("overlap", 0.0) for r in results) / max(1, len(results)),
            "avg_citation_recall": sum(r.metrics.get("citation_recall", 0.0) for r in results)
            / max(1, len(results)),
            "avg_tool_call_recall": sum(r.metrics.get("tool_call_recall", 0.0) for r in results)
            / max(1, len(results)),
        },
        system=system.name(),
        dataset=dataset_path,
        started_at=started_at,
        finished_at=now_iso(),
        duration_ms=ms_since(t0),
    )

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(orjson.dumps(report.model_dump(), option=orjson.OPT_INDENT_2))

    return report
