from __future__ import annotations

import csv
from pathlib import Path
from typing import Literal, TypedDict

Team = Literal["A", "B"]
ActionType = Literal["ban", "pick"]

class DraftAction(TypedDict):
    match_id: str
    action_number: int
    team: Team
    action_type: ActionType
    position: str | None
    brawler: str


def validate_complete_draft(actions: list[DraftAction]) -> None:
    if not actions:
        raise ValueError("draft must contain actions")
    if {row["team"] for row in actions} != {"A", "B"}:
        raise ValueError("draft must contain both teams")
    if any(not row["brawler"].strip() for row in actions):
        raise ValueError("brawler is required")
    picks = [row for row in actions if row["action_type"] == "pick"]
    if len(picks) != 6 or {row["position"] for row in picks} != {"first", "mid", "last"}:
        raise ValueError("complete draft requires six picks with first, mid and last positions")


def read_actions(path: Path) -> list[DraftAction]:
    with path.open(newline="") as file:
        rows = [DraftAction(**row, action_number=int(row["action_number"])) for row in csv.DictReader(file)]
    validate_complete_draft(rows)
    return rows
