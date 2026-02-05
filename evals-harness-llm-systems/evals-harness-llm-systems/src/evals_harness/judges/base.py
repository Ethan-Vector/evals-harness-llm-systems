from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict

from ..schemas import Scenario, AnswerOutput


class Judge(ABC):
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def score(self, scenario: Scenario, output: AnswerOutput) -> Dict[str, Any]: ...
