from __future__ import annotations

from typing import Any, Dict

from rich.console import Console
from rich.table import Table

from .schemas import RunReport


def pretty_print(report: RunReport) -> None:
    console = Console()
    table = Table(title=f"Eval report: {report.system} (passed {report.passed}/{report.total})")
    table.add_column("Case")
    table.add_column("OK")
    table.add_column("Overlap")
    table.add_column("CitationRecall")
    table.add_column("ToolRecall")

    for r in report.results:
        m = r.metrics or {}
        table.add_row(
            r.id,
            "yes" if r.ok else "no",
            f"{m.get('overlap', 0.0):.2f}",
            f"{m.get('citation_recall', 0.0):.2f}",
            f"{m.get('tool_call_recall', 0.0):.2f}",
        )
    console.print(table)
