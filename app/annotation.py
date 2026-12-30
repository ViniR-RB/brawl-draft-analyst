from __future__ import annotations
from typing import Literal
from pydantic import BaseModel, Field
from .dataset import DraftAction, validate_complete_draft
class DraftAnnotation(BaseModel):
    match_id: str = Field(min_length=1); patch: str = Field(min_length=1); mode: str = Field(min_length=1); map: str = Field(min_length=1); winning_team: Literal["A", "B"]; actions: list[DraftAction] = Field(min_length=1)
    def validate_draft(self) -> None: validate_complete_draft(self.actions)
