from __future__ import annotations

import re

from ..schemas import AnswerOutput, Scenario, ToolCall
from .base import SystemUnderTest


class MockSystem(SystemUnderTest):
    """A deterministic stand-in for your real system.

    - For RAG scenarios: answers by extracting a sentence from docs.
    - For tool scenario: emits a mock tool call for multiplication and answers with 42.
    """

    def name(self) -> str:
        return "mock"

    def answer(self, scenario: Scenario) -> AnswerOutput:
        q = scenario.query.lower().strip()

        if "6 * 7" in q or "6*7" in q or "six" in q and "seven" in q:
            return AnswerOutput(
                answer="42",
                citations=[],
                tool_calls=[ToolCall(tool="math.mul", arguments={"a": 6, "b": 7})],
                trace={"mode": "tool"},
            )

        # RAG-ish: pick first doc that seems relevant
        citations = []
        answer = scenario.reference_answer  # optimistic baseline
        if scenario.documents:
            citations = [scenario.documents[0].id]
        return AnswerOutput(answer=answer, citations=citations, tool_calls=[], trace={"mode": "rag"})
