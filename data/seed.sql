-- Canonical reference data. Update from official game data when a patch changes.
CREATE TABLE IF NOT EXISTS brawlers (
  brawler_id TEXT PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  active INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1))
);
CREATE TABLE IF NOT EXISTS game_maps (
  map_id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  mode TEXT NOT NULL,
  active INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
  UNIQUE(name, mode)
);

INSERT OR IGNORE INTO brawlers (brawler_id, name) VALUES
 ('gene','Gene'), ('gale','Gale'), ('max','Max'), ('fang','Fang'),
 ('cordelius','Cordelius'), ('shelly','Shelly'), ('mortis','Mortis'), ('edgar','Edgar');

INSERT OR IGNORE INTO game_maps (map_id, name, mode) VALUES
 ('canal-grande','Canal Grande','knockout'),
 ('golden-arm','Golden Arm','knockout'),
 ('shooting-star','Shooting Star','bounty'),
 ('hard-rock-mine','Hard Rock Mine','gem-grab'),
 ('pinball-dreams','Pinball Dreams','brawl-ball');
