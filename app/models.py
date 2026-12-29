from __future__ import annotations
from typing import Literal
from pydantic import BaseModel, Field

class SourceMatch(BaseModel):
    source_match_id: str = Field(min_length=1)
    tournament_id: str = Field(min_length=1)
    series_id: str | None = None
    phase: str | None = None
    team_a: str | None = None
    team_b: str | None = None
    vod_url: str = Field(min_length=1)
    vod_timestamp: str | None = None
    status: Literal["pending", "annotating", "reviewed", "rejected"] = "pending"
