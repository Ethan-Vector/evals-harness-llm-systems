from __future__ import annotations

import json

import typer
from rich.console import Console

from .reporting import pretty_print
from .runner import run as run_eval
from .schemas import RunReport


app = typer.Typer(no_args_is_help=True)
console = Console()


@app.command()
def run(
    dataset: str = typer.Argument(...),
    system: str = typer.Option("mock"),
    judge: str = typer.Option("none"),
    out: str = typer.Option("out/report.json"),
    min_overlap: float = typer.Option(0.55),
    min_citation_recall: float = typer.Option(0.5),
    min_tool_recall: float = typer.Option(1.0),
    pretty: bool = typer.Option(True),
) -> None:
    report = run_eval(
        dataset_path=dataset,
        system_name=system,
        judge_name=judge,
        out_path=out,
        min_overlap=min_overlap,
        min_citation_recall=min_citation_recall,
        min_tool_recall=min_tool_recall,
    )
    if pretty:
        pretty_print(report)
    console.print(f"\nWrote report to {out}")


@app.command()
def summarize(path: str = typer.Argument(...)) -> None:
    data = json.loads(open(path, "r", encoding="utf-8").read())
    report = RunReport.model_validate(data)
    pretty_print(report)
    console.print("\nAggregates:")
    console.print(json.dumps(report.aggregates, indent=2))
