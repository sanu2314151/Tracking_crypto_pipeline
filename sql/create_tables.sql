CREATE TABLE IF NOT EXISTS raw_stories (
    id          SERIAL PRIMARY KEY,
    story_id    INTEGER NOT NULL,
    title       TEXT,
    url         TEXT,
    score       INTEGER,
    by          TEXT,
    descendants INTEGER,
    time        BIGINT,
    fetched_at  TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS stories (
    story_id    INTEGER PRIMARY KEY,
    title       TEXT,
    url         TEXT,
    score       INTEGER,
    by          TEXT,
    descendants INTEGER,
    posted_at   TIMESTAMP,
    updated_at  TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS pipeline_runs (
    id            SERIAL PRIMARY KEY,
    started_at    TIMESTAMP DEFAULT NOW(),
    finished_at   TIMESTAMP,
    status        TEXT CHECK (status IN ('running', 'success', 'failed')),
    rows_fetched  INTEGER DEFAULT 0,
    rows_upserted INTEGER DEFAULT 0,
    error_message TEXT
);