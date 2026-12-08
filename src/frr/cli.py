from __future__ import annotations

import argparse
import calendar
import json
import re
import sys
from datetime import date
from pathlib import Path

from .evidence import evidence_by_node, load_batch
from .graph import load_graph, select_slice
from .report import render_markdown, render_summary, write_jsonl
from .scoring import score_nodes
from .validation import read_jsonl, validate_traceability

ROOT = Path(__file__).resolve().parents[2]


def screen_as_of(month: str) -> str:
    """Anchor a month's screen on its 30th, or its last day if the month is shorter."""
    year, month_number = (int(part) for part in month.split("-"))
    day = min(30, calendar.monthrange(year, month_number)[1])
    return date(year, month_number, day).isoformat()


def build_report(month: str, slice_name: str) -> tuple[Path, Path]:
    graph = load_graph(ROOT / "data" / "chip_graph_export.json")
    # Validate the slice before touching the filesystem so an unsupported
    # --slice reports the clean guard message instead of a missing-CSV error.
    nodes = select_slice(graph["nodes"], slice_name)
    evidence_csv = ROOT / "data" / "evidence" / f"{month}-{slice_name}.csv"
    if not evidence_csv.exists():
        raise FileNotFoundError(
            f"no evidence file for month {month} slice {slice_name} "
            f"(expected {evidence_csv.relative_to(ROOT).as_posix()})"
        )
    evidence, cutoff = load_batch(evidence_csv)
    if cutoff and cutoff[:7] != month:
        raise ValueError(f"{evidence_csv.name}: screen date {cutoff} is outside {month}")
    scores = score_nodes(nodes, evidence_by_node(evidence), cutoff or screen_as_of(month))
    score_path = ROOT / "data" / "scores" / slice_name / f"{month}.jsonl"
    evidence_path = ROOT / "data" / "evidence" / f"{month}-{slice_name}.jsonl"
    report_path = ROOT / "reports" / f"{month}-{slice_name}.md"
    write_jsonl(score_path, [row.to_dict() for row in scores])
    write_jsonl(evidence_path, [item.to_dict() for item in evidence])
    render_markdown(report_path, scores, evidence, cutoff=cutoff)
    validate_traceability(score_path, evidence_path)
    return score_path, report_path


def validate_reports() -> None:
    for score_path in (ROOT / "data" / "scores").glob("*/*.jsonl"):
        month = score_path.stem
        slice_name = score_path.parent.name
        evidence_path = ROOT / "data" / "evidence" / f"{month}-{slice_name}.jsonl"
        validate_traceability(score_path, evidence_path)


def show_summary(
    slice_name: str = "substrate-osat",
    month: str | None = None,
    evaluated_on: date | None = None,
) -> str:
    directory = ROOT / "data" / "scores" / slice_name
    if month is None:
        snapshots = sorted(directory.glob("????-??.jsonl"))
        if not snapshots:
            raise FileNotFoundError(f"no committed screen for {slice_name}")
        month = snapshots[-1].stem
    score_path = directory / f"{month}.jsonl"
    evidence_path = ROOT / "data" / "evidence" / f"{month}-{slice_name}.jsonl"
    if not score_path.exists():
        raise FileNotFoundError(
            f"no committed screen for {month} ({slice_name}) "
            f"(expected {score_path.relative_to(ROOT).as_posix()})"
        )
    scores = read_jsonl(score_path)
    evidence = read_jsonl(evidence_path)
    return render_summary(scores, evidence, evaluated_on=evaluated_on)


def _iso_date(value: str) -> date:
    # date.fromisoformat also takes 20261019 and 2026-W43-1; hold input to the
    # documented YYYY-MM-DD form.
    try:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
            raise ValueError
        return date.fromisoformat(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected YYYY-MM-DD, got {value!r}") from None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="frr")
    sub = parser.add_subparsers(dest="command", required=True)
    score = sub.add_parser("score")
    score.add_argument("--slice", default="substrate-osat")
    score.add_argument("--month", default="2026-06")
    sub.add_parser("validate")
    show = sub.add_parser("show", help="print the committed ranked disruption screen")
    show.add_argument("--slice", default="substrate-osat")
    show.add_argument("--month", help="committed YYYY-MM screen (default: latest)")
    show.add_argument(
        "--evaluated-on",
        type=_iso_date,
        default=None,
        metavar="YYYY-MM-DD",
        help="date to judge horizon applicability on (default: today)",
    )
    args = parser.parse_args(argv)
    try:
        if args.command == "show":
            print(show_summary(args.slice, args.month, args.evaluated_on))
            return 0
        if args.command == "score":
            score_path, report_path = build_report(args.month, args.slice)
            print(
                json.dumps(
                    {
                        "score_path": score_path.relative_to(ROOT).as_posix(),
                        "report_path": report_path.relative_to(ROOT).as_posix(),
                    },
                    sort_keys=True,
                )
            )
            return 0
        validate_reports()
        print("valid: reports")
        return 0
    except (OSError, ValueError) as error:
        # Bad month/slice or malformed committed data: report the input and
        # what was expected on stderr instead of a stack trace.
        print(f"frr: {error}", file=sys.stderr)
        return 1

