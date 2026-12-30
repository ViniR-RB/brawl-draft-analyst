from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from .dataset import DraftAction, validate_complete_draft


def load_draft_records(path: str | Path) -> list[DraftAction]:
    source = Path(path)
    payload: Any = json.loads(source.read_text()) if source.suffix == ".json" else _csv(source)
    actions = [DraftAction(**row) for row in payload]
    validate_complete_draft(actions)
    return actions


def _csv(path: Path) -> list[dict[str, Any]]:
    import csv
    with path.open(newline="") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        row["action_number"] = int(row["action_number"])
    return rows
