from __future__ import annotations
from pathlib import Path
from typing import Any
from .dataset import DraftAction, validate_complete_draft

def import_actions(path: str | Path) -> list[DraftAction]:
    source = Path(path)
    import json, csv
    rows: list[dict[str, Any]] = json.loads(source.read_text()) if source.suffix == ".json" else list(csv.DictReader(source.open(newline="")))
    for row in rows:
        row["action_number"] = int(row["action_number"])
    actions = [DraftAction(**row) for row in rows]
    validate_complete_draft(actions)
    return actions
