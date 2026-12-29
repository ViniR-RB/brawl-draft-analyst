from __future__ import annotations
from collections import defaultdict
from pathlib import Path
import csv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Brawl Draft Analyst API", version="0.1.0")
DATA = Path(__file__).parents[1] / "data" / "matches.csv"

class DraftRequest(BaseModel):
    mode: str = Field(min_length=1)
    map: str = Field(min_length=1)
    patch: str = Field(min_length=1)
    bans: list[str] = []
    ally_picks: list[str] = []
    enemy_picks: list[str] = []
    position: str = Field(pattern="^(first|mid|last)$")

class Recommendation(BaseModel):
    brawler: str
    win_probability: float
    confidence: str
    sample_size: int

class RecommendationResponse(BaseModel):
    model_version: str
    recommendations: list[Recommendation]

def load_matches() -> list[dict[str, str]]:
    if not DATA.exists():
        return []
    with DATA.open(newline="") as f:
        return list(csv.DictReader(f))

def recommend(req: DraftRequest, rows: list[dict[str, str]]) -> list[Recommendation]:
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
    return sorted(ranked, key=lambda x: x.win_probability, reverse=True)[:5]

@app.get("/health")
def health():
    return {"status": "ok", "matches": len(load_matches())}

@app.post("/v1/recommendations", response_model=RecommendationResponse)
def recommendations(req: DraftRequest):
    return RecommendationResponse(model_version="baseline-v0.1", recommendations=recommend(req, load_matches()))
