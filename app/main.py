from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path
from typing import Literal, TypedDict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .catalog import list_source_matches as db_list_source_matches, save_source_match
from .models import SourceMatch

DATA = Path(__file__).parents[1] / "data" / "matches.csv"


class MatchRow(TypedDict):
    match_id: str
    mode: str
    map: str
    patch: str
    position: str
    brawler: str
    result: str


class DraftRequest(BaseModel):
    map: str = Field(min_length=1)
    first_pick_team: Literal["A", "B"]
    my_team: Literal["A", "B"]
    position: Literal["first", "mid", "last"]
    bans: list[str] = Field(default_factory=list)
    ally_picks: list[str] = Field(default_factory=list)
    enemy_picks: list[str] = Field(default_factory=list)
    mode: str = Field(default="unknown", min_length=1)
    patch: str = Field(default="current", min_length=1)


class Recommendation(BaseModel):
    brawler: str
    win_probability: float = Field(ge=0, le=1)
    confidence: Literal["low", "medium", "high"]
    sample_size: int = Field(ge=1)


class RecommendationResponse(BaseModel):
    model_version: str
    recommendations: list[Recommendation] = Field(min_length=1)


def load_matches() -> list[MatchRow]:
    if not DATA.exists():
        return []
    with DATA.open(newline="") as file:
        return list(csv.DictReader(file))  # type: ignore[return-value]


def recommend(req: DraftRequest, rows: list[MatchRow]) -> list[Recommendation]:
    blocked = set(req.bans + req.ally_picks + req.enemy_picks)
    stats: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for row in rows:
        if row["mode"] != req.mode or row["map"] != req.map or row["patch"] != req.patch:
            continue
        if row["position"] != req.position or row["brawler"] in blocked:
            continue
        stats[row["brawler"]][0] += 1
        stats[row["brawler"]][1] += row["result"] == "win"
    if not stats:
        raise HTTPException(422, "No matching complete professional drafts in dataset")
    ranked = []
    for brawler, (sample, wins) in stats.items():
        probability = (wins + 0.5 * 10) / (sample + 10)
        confidence = "high" if sample >= 100 else "medium" if sample >= 30 else "low"
        ranked.append(Recommendation(brawler=brawler, win_probability=round(probability, 4), confidence=confidence, sample_size=sample))
    return sorted(ranked, key=lambda item: item.win_probability, reverse=True)[:5]


def create_app(rows: list[MatchRow] | None = None, database: str | Path | None = None) -> FastAPI:
    api = FastAPI(title="Brawl Draft Analyst API", version="0.1.0")
    dataset = load_matches() if rows is None else rows
    catalog: dict[str, SourceMatch] = {}

    @api.get("/health")
    def health() -> dict[str, int | str]:
        return {"status": "ok", "matches": len(dataset)}

    @api.post("/v1/recommendations", response_model=RecommendationResponse)
    def recommendations(req: DraftRequest) -> RecommendationResponse:
        return RecommendationResponse(model_version="baseline-v0.1", recommendations=recommend(req, dataset))

    @api.post("/v1/source-matches", response_model=SourceMatch, status_code=201)
    def create_source_match(match: SourceMatch) -> SourceMatch:
        if database is not None:
            try:
                return save_source_match(match, database)
            except ValueError as error:
                raise HTTPException(409, str(error)) from error
        if match.source_match_id in catalog:
            raise HTTPException(409, "source match already exists")
        catalog[match.source_match_id] = match
        return match

    @api.get("/v1/source-matches", response_model=list[SourceMatch])
    def list_source_matches(status: Literal["pending", "annotating", "reviewed", "rejected"] | None = None) -> list[SourceMatch]:
        if database is not None:
            return db_list_source_matches(status=status, database=database)
        return [match for match in catalog.values() if status is None or match.status == status]

    return api


app = create_app()
