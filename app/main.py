from __future__ import annotations
import csv
from collections import defaultdict
from pathlib import Path
from typing import Literal, TypedDict
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .catalog import list_source_matches as db_list_source_matches, save_source_match
from .models import SourceMatch
from .source_queue import import_source_queue
DATA = Path(__file__).parents[1] / "data" / "matches.csv"
class MatchRow(TypedDict):
    match_id: str; mode: str; map: str; patch: str; position: str; brawler: str; result: str
class DraftRequest(BaseModel):
    map: str = Field(min_length=1)
    first_pick_team: Literal["my_team", "enemy"]
    my_team_picks: list[str] = Field(default_factory=list)
    enemy_picks: list[str] = Field(default_factory=list)
    bans: list[str] = Field(default_factory=list)
    mode: str = Field(default="unknown", min_length=1)
    patch: str = Field(default="current", min_length=1)
class DraftTurn(BaseModel):
    team: Literal["my_team", "enemy"]
    position: Literal["first", "mid", "last"]
    pick_number: int = Field(ge=1, le=3)
class Recommendation(BaseModel):
    brawler: str; win_probability: float = Field(ge=0, le=1); confidence: Literal["low", "medium", "high"]; sample_size: int = Field(ge=1)
class RecommendationResponse(BaseModel):
    model_version: str; next_pick: DraftTurn; recommendations: list[Recommendation] = Field(min_length=1)
def load_matches() -> list[MatchRow]:
    if not DATA.exists(): return []
    with DATA.open(newline="") as file: return list(csv.DictReader(file)) # type: ignore[return-value]
def next_pick(req: DraftRequest) -> DraftTurn:
    counts = {"my_team": len(req.my_team_picks), "enemy": len(req.enemy_picks)}
    if max(counts.values()) > 3 or abs(counts["my_team"] - counts["enemy"]) > 1: raise HTTPException(422, "Invalid draft pick counts")
    total = sum(counts.values())
    if total >= 6: raise HTTPException(422, "Draft is complete")
    team = req.first_pick_team if total < 2 or total >= 4 else ("enemy" if req.first_pick_team == "my_team" else "my_team")
    count = counts[team]
    return DraftTurn(team=team, position=["first", "mid", "last"][count], pick_number=count + 1)
def recommend(req: DraftRequest, rows: list[MatchRow], position: str) -> list[Recommendation]:
    blocked = set(req.bans + req.my_team_picks + req.enemy_picks); stats: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for row in rows:
        if row["mode"] != req.mode or row["map"] != req.map or row["patch"] != req.patch or row["position"] != position or row["brawler"] in blocked: continue
        stats[row["brawler"]][0] += 1; stats[row["brawler"]][1] += row["result"] == "win"
    if not stats: raise HTTPException(422, "No matching complete professional drafts in dataset")
    return sorted([Recommendation(brawler=b, win_probability=round((w + 5) / (n + 10), 4), confidence="high" if n >= 100 else "medium" if n >= 30 else "low", sample_size=n) for b, (n, w) in stats.items()], key=lambda x: x.win_probability, reverse=True)[:5]
def create_app(rows: list[MatchRow] | None = None, database: str | Path | None = None) -> FastAPI:
    api = FastAPI(title="Brawl Draft Analyst API", version="0.1.0"); dataset = load_matches() if rows is None else rows; catalog: dict[str, SourceMatch] = {}
    @api.get("/health")
    def health() -> dict[str, int | str]: return {"status": "ok", "matches": len(dataset)}
    @api.post("/v1/recommendations", response_model=RecommendationResponse)
    def recommendations(req: DraftRequest) -> RecommendationResponse:
        turn = next_pick(req); return RecommendationResponse(model_version="baseline-v0.1", next_pick=turn, recommendations=recommend(req, [r for r in dataset if r["map"] == req.map], turn.position))
    @api.post("/v1/source-matches", response_model=SourceMatch, status_code=201)
    def create_source_match(match: SourceMatch) -> SourceMatch:
        if database is not None:
            try: return save_source_match(match, database)
            except ValueError as error: raise HTTPException(409, str(error)) from error
        if match.source_match_id in catalog: raise HTTPException(409, "source match already exists")
        catalog[match.source_match_id] = match; return match
    @api.post("/v1/source-matches/{source_match_id}/annotation")
    def annotate_source_match(source_match_id: str, annotation: DraftAnnotation) -> dict[str, str]:
        if database is None: raise HTTPException(422, "database is required for annotations")
        try:
            save_annotation(source_match_id, annotation, database)
        except ValueError as error:
            raise HTTPException(422, str(error)) from error
        return {"source_match_id": source_match_id, "status": "reviewed"}

    @api.post("/v1/source-matches/import")
    def import_sources(path: str) -> dict[str, int]:
        if database is None: raise HTTPException(422, "database is required for imports")
        return {"imported": import_source_queue(path, database)}

    @api.patch("/v1/source-matches/{source_match_id}", response_model=SourceMatch)
    def update_source_match(source_match_id: str, status: Literal["pending", "annotating", "reviewed", "rejected"] | None = None, vod_timestamp: str | None = None) -> SourceMatch:
        if database is None: raise HTTPException(422, "database is required for updates")
        from .catalog import connect
        with connect(database) as db:
            row = db.execute("SELECT * FROM source_matches WHERE source_match_id = ?", (source_match_id,)).fetchone()
            if row is None: raise HTTPException(404, "source match not found")
            db.execute("UPDATE source_matches SET status = COALESCE(?, status), vod_timestamp = COALESCE(?, vod_timestamp) WHERE source_match_id = ?", (status, vod_timestamp, source_match_id))
            row = db.execute("SELECT * FROM source_matches WHERE source_match_id = ?", (source_match_id,)).fetchone()
        return SourceMatch(**dict(row))

    @api.get("/v1/source-matches", response_model=list[SourceMatch])
    def list_source_matches(status: Literal["pending", "annotating", "reviewed", "rejected"] | None = None) -> list[SourceMatch]:
        return db_list_source_matches(status=status, database=database) if database is not None else [m for m in catalog.values() if status is None or m.status == status]
    return api
app = create_app()

from .annotation import DraftAnnotation
from .annotation_service import save_annotation

# endpoint is registered by create_app in the next module revision
