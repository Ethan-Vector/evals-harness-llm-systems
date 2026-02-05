from __future__ import annotations

from typing import Any, Dict

from ..metrics.answer_quality import basic_overlap_score
from ..schemas import AnswerOutput, Scenario
from .base import Judge


class MockJudge(Judge):
    def name(self) -> str:
        return "mock_judge"

    def score(self, scenario: Scenario, output: AnswerOutput) -> Dict[str, Any]:
        # Deterministic "judge": reuse overlap as a proxy
        return {"judge_overlap": basic_overlap_score(output.answer, scenario.reference_answer)["overlap"]}
