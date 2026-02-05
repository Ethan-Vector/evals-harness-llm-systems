from __future__ import annotations

from abc import ABC, abstractmethod

from ..schemas import AnswerOutput, Scenario


class SystemUnderTest(ABC):
    """Adapter interface for the system being evaluated."""

    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def answer(self, scenario: Scenario) -> AnswerOutput: ...
