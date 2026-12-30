CREATE TABLE IF NOT EXISTS matches (
  match_id TEXT PRIMARY KEY, tournament TEXT NOT NULL, series_id TEXT,
  vod_url TEXT NOT NULL, vod_timestamp TEXT, played_at TEXT NOT NULL,
  patch TEXT NOT NULL, mode TEXT NOT NULL, map TEXT NOT NULL,
  winning_team TEXT NOT NULL CHECK (winning_team IN ('A', 'B')),
  annotation_confidence TEXT NOT NULL CHECK (annotation_confidence IN ('low', 'medium', 'high')),
  source TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS draft_actions (
  match_id TEXT NOT NULL REFERENCES matches(match_id), action_number INTEGER NOT NULL,
  team TEXT NOT NULL CHECK (team IN ('A', 'B')), action_type TEXT NOT NULL CHECK (action_type IN ('ban', 'pick')),
  position TEXT CHECK (position IN ('first', 'mid', 'last')), brawler TEXT NOT NULL,
  PRIMARY KEY (match_id, action_number)
);
CREATE TABLE IF NOT EXISTS balance_changes (
  id INTEGER PRIMARY KEY, brawler TEXT NOT NULL, patch TEXT NOT NULL,
  effective_at TEXT NOT NULL, attribute TEXT NOT NULL, old_value TEXT,
  new_value TEXT, source_url TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS brawlers (
  brawler_id TEXT PRIMARY KEY, name TEXT NOT NULL UNIQUE,
  active INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1))
);
CREATE TABLE IF NOT EXISTS game_maps (
  map_id TEXT PRIMARY KEY, name TEXT NOT NULL, mode TEXT NOT NULL,
  active INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)), UNIQUE(name, mode)
);
CREATE TABLE IF NOT EXISTS tournaments (
  tournament_id TEXT PRIMARY KEY, name TEXT NOT NULL, year INTEGER NOT NULL,
  source TEXT NOT NULL, source_url TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS source_matches (
  source_match_id TEXT PRIMARY KEY, tournament_id TEXT NOT NULL REFERENCES tournaments(tournament_id),
  series_id TEXT, phase TEXT, team_a TEXT, team_b TEXT, vod_url TEXT NOT NULL,
  vod_timestamp TEXT, status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','annotating','reviewed','rejected')),
  UNIQUE(tournament_id, vod_url, vod_timestamp)
);
