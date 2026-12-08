from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

from .models import EvidenceItem


def load_batch(path: Path) -> tuple[list[EvidenceItem], str | None]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    cutoffs = {row.get("screen_as_of") for row in rows}
    if len(cutoffs) > 1:
        raise ValueError(f"{path.name}: evidence rows have different screen dates")
    cutoff = next(iter(cutoffs), None)
    if cutoff:
        screen_date = date.fromisoformat(cutoff)
        if any(date.fromisoformat(row["extracted_on"]) > screen_date for row in rows):
            raise ValueError(f"{path.name}: evidence was collected after the screen date")
    items: list[EvidenceItem] = []
    for row in rows:
        items.append(
            EvidenceItem(
                evidence_id=row["evidence_id"],
                node_id=row["node_id"],
                source_kind=row["source_kind"],
                source_url=row["source_url"],
                extracted_on=row["extracted_on"],
                claim=row["claim"],
            )
        )
    return items, cutoff


def load_evidence(path: Path) -> list[EvidenceItem]:
    items, _ = load_batch(path)
    return items


def evidence_by_node(items: list[EvidenceItem]) -> dict[str, list[EvidenceItem]]:
    grouped: dict[str, list[EvidenceItem]] = {}
    for item in items:
        grouped.setdefault(item.node_id, []).append(item)
    return grouped

