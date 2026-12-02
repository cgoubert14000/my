"""SQLite storage layer."""
import os
import sqlite3
import threading
import time
from contextlib import contextmanager

DATA_DIR = os.environ.get("DATA_DIR", os.path.join(os.path.dirname(os.path.dirname(__file__)), "data"))
DB_PATH = os.path.join(DATA_DIR, "panel.db")

_local = threading.local()

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT
);

CREATE TABLE IF NOT EXISTS sources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL DEFAULT 'm3u',          -- m3u | archive_movies | archive_series | local
    url TEXT NOT NULL DEFAULT '',
    kind TEXT NOT NULL DEFAULT 'auto',         -- auto | live | movie | series
    category_prefix TEXT NOT NULL DEFAULT '',
    enabled INTEGER NOT NULL DEFAULT 1,
    epg_url TEXT NOT NULL DEFAULT '',
    epg_detected TEXT NOT NULL DEFAULT '',
    max_items INTEGER NOT NULL DEFAULT 0,
    last_refresh INTEGER,
    last_status TEXT,
    item_count INTEGER NOT NULL DEFAULT 0,
    preset_key TEXT
);

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT NOT NULL,                        -- live | movie | series
    name TEXT NOT NULL,
    enabled INTEGER NOT NULL DEFAULT 1,
    sort INTEGER NOT NULL DEFAULT 0,
    UNIQUE(type, name)
);

CREATE TABLE IF NOT EXISTS streams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER NOT NULL,
    type TEXT NOT NULL,                        -- live | movie
    name TEXT NOT NULL,
    url TEXT NOT NULL,
    logo TEXT NOT NULL DEFAULT '',
    epg_id TEXT NOT NULL DEFAULT '',
    category_id INTEGER,
    container TEXT NOT NULL DEFAULT '',
    user_agent TEXT NOT NULL DEFAULT '',
    referrer TEXT NOT NULL DEFAULT '',
    plot TEXT NOT NULL DEFAULT '',
    year TEXT NOT NULL DEFAULT '',
    added INTEGER NOT NULL,
    seen INTEGER NOT NULL DEFAULT 0,
    alive INTEGER,                             -- NULL = untested, 1 = ok, 0 = dead
    checked_at INTEGER,
    enabled INTEGER NOT NULL DEFAULT 1,
    UNIQUE(source_id, url)
);
CREATE INDEX IF NOT EXISTS idx_streams_type_cat ON streams(type, category_id);

CREATE TABLE IF NOT EXISTS series (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER NOT NULL,
    skey TEXT NOT NULL,
    name TEXT NOT NULL,
    cover TEXT NOT NULL DEFAULT '',
    plot TEXT NOT NULL DEFAULT '',
    year TEXT NOT NULL DEFAULT '',
    category_id INTEGER,
    remote_ref TEXT NOT NULL DEFAULT '',       -- e.g. archive.org identifier (episodes loaded lazily)
    episodes_loaded INTEGER NOT NULL DEFAULT 0,
    added INTEGER NOT NULL,
    seen INTEGER NOT NULL DEFAULT 0,
    UNIQUE(source_id, skey)
);
CREATE INDEX IF NOT EXISTS idx_series_cat ON series(category_id);

CREATE TABLE IF NOT EXISTS episodes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    series_id INTEGER NOT NULL,
    season INTEGER NOT NULL DEFAULT 1,
    episode_num INTEGER NOT NULL DEFAULT 1,
    title TEXT NOT NULL,
    url TEXT NOT NULL,
    container TEXT NOT NULL DEFAULT 'mp4',
    added INTEGER NOT NULL,
    seen INTEGER NOT NULL DEFAULT 0,
    UNIQUE(series_id, url)
);
CREATE INDEX IF NOT EXISTS idx_episodes_series ON episodes(series_id);

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    exp_date INTEGER,                          -- NULL = unlimited
    max_connections INTEGER NOT NULL DEFAULT 1,
    enabled INTEGER NOT NULL DEFAULT 1,
    is_trial INTEGER NOT NULL DEFAULT 0,
    allow_live INTEGER NOT NULL DEFAULT 1,
    allow_movie INTEGER NOT NULL DEFAULT 1,
    allow_series INTEGER NOT NULL DEFAULT 1,
    notes TEXT NOT NULL DEFAULT '',
    created_at INTEGER NOT NULL,
    last_seen INTEGER
);

CREATE TABLE IF NOT EXISTS connections (
    user_id INTEGER NOT NULL,
    ip TEXT NOT NULL,
    stream TEXT NOT NULL DEFAULT '',
    last_seen INTEGER NOT NULL,
    PRIMARY KEY(user_id, ip)
);
"""

DEFAULT_SETTINGS = {
    "server_name": "Mon Panel IPTV",
    "public_url": "",               # e.g. http://mon-serveur:8080 (empty = auto from request)
    "proxy_mode": "auto",           # auto | always | never
    "hide_dead": "1",
    "epg_url": "",                  # manual override for xmltv.php
    "refresh_interval_hours": "12",
    "timezone": "Europe/Paris",
    "connection_window": "90",      # seconds a connection stays "active"
}


def connect() -> sqlite3.Connection:
    conn = getattr(_local, "conn", None)
    if conn is None:
        os.makedirs(DATA_DIR, exist_ok=True)
        conn = sqlite3.connect(DB_PATH, timeout=60, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
        conn.execute("PRAGMA foreign_keys=OFF")
        _local.conn = conn
    return conn


@contextmanager
def tx():
    conn = connect()
    try:
        conn.execute("BEGIN")
        yield conn
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise


def init():
    conn = connect()
    conn.executescript(SCHEMA)
    for k, v in DEFAULT_SETTINGS.items():
        conn.execute("INSERT OR IGNORE INTO settings(key, value) VALUES (?, ?)", (k, v))
    conn.commit()


def q(sql, params=()):
    return [dict(r) for r in connect().execute(sql, params).fetchall()]


def q1(sql, params=()):
    r = connect().execute(sql, params).fetchone()
    return dict(r) if r else None


def run(sql, params=()):
    conn = connect()
    cur = conn.execute(sql, params)
    conn.commit()
    return cur


def get_setting(key, default=None):
    r = q1("SELECT value FROM settings WHERE key = ?", (key,))
    if r is None:
        return DEFAULT_SETTINGS.get(key, default)
    return r["value"]


def set_setting(key, value):
    run("INSERT INTO settings(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (key, str(value)))


def all_settings():
    s = dict(DEFAULT_SETTINGS)
    for r in q("SELECT key, value FROM settings"):
        s[r["key"]] = r["value"]
    return s


def now() -> int:
    return int(time.time())


def category_id(conn, ctype: str, name: str, cache: dict) -> int:
    name = (name or "").strip() or "Divers"
    key = (ctype, name)
    if key in cache:
        return cache[key]
    row = conn.execute("SELECT id FROM categories WHERE type = ? AND name = ?", (ctype, name)).fetchone()
    if row:
        cid = row[0]
    else:
        cid = conn.execute("INSERT INTO categories(type, name) VALUES (?, ?)", (ctype, name)).lastrowid
    cache[key] = cid
    return cid
