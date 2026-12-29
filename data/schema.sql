CREATE TABLE matches (
  match_id TEXT PRIMARY KEY, tournament TEXT NOT NULL, series_id TEXT,
  vod_url TEXT NOT NULL, vod_timestamp TEXT, played_at TEXT NOT NULL,
  patch TEXT NOT NULL, mode TEXT NOT NULL, map TEXT NOT NULL,
  winning_team TEXT NOT NULL CHECK (winning_team IN ('A', 'B')),
  annotation_confidence TEXT NOT NULL CHECK (annotation_confidence IN ('low', 'medium', 'high')),
  source TEXT NOT NULL
);
CREATE TABLE draft_actions (
  match_id TEXT NOT NULL REFERENCES matches(match_id), action_number INTEGER NOT NULL,
  team TEXT NOT NULL CHECK (team IN ('A', 'B')), action_type TEXT NOT NULL CHECK (action_type IN ('ban', 'pick')),
  position TEXT CHECK (position IN ('first', 'mid', 'last')), brawler TEXT NOT NULL,
  PRIMARY KEY (match_id, action_number)
);
CREATE TABLE balance_changes (
  id INTEGER PRIMARY KEY, brawler TEXT NOT NULL, patch TEXT NOT NULL,
  effective_at TEXT NOT NULL, attribute TEXT NOT NULL, old_value TEXT,
  new_value TEXT, source_url TEXT NOT NULL
);
