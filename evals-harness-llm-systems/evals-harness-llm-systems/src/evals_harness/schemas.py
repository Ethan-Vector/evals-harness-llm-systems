from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class Document(BaseModel):
    id: str
    text: str


class ExpectedToolCall(BaseModel):
    tool: str
    arguments: Dict[str, Any] = Field(default_factory=dict)


class Scenario(BaseModel):
    id: str
    query: str
    reference_answer: str
    documents: List[Document] = Field(default_factory=list)
    expected_citations: List[str] = Field(default_factory=list)
    expected_tool_calls: List[ExpectedToolCall] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)


class ToolCall(BaseModel):
    tool: str
    arguments: Dict[str, Any] = Field(default_factory=dict)


class AnswerOutput(BaseModel):
    answer: str
    citations: List[str] = Field(default_factory=list)
    tool_calls: List[ToolCall] = Field(default_factory=list)
    trace: Dict[str, Any] = Field(default_factory=dict)


class CaseResult(BaseModel):
    id: str
    ok: bool
    metrics: Dict[str, Any] = Field(default_factory=dict)
    errors: List[str] = Field(default_factory=list)
    output: Optional[AnswerOutput] = None


class RunReport(BaseModel):
    total: int
    passed: int
    failed: int
    results: List[CaseResult]
    aggregates: Dict[str, Any] = Field(default_factory=dict)
    system: str
    dataset: str
    started_at: str
    finished_at: str
    duration_ms: int
