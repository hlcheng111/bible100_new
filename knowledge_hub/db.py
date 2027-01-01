# -*- coding: utf-8 -*-
"""
SQLite + FTS5 database schema (v1.1) for the 5TB Cross-Drive Knowledge Hub.
Includes:
- status ('active' | 'missing') + missing_at for safe deletion/offline handling
- rights_status ('local_only' | 'church_internal' | 'public_ok' | 'needs_review')
- zheng_code (聖詩史話碼)
- FTS5 trigram tokenizer (with CJK S2T/T2S query expansion in search_helper.py)
"""

from __future__ import annotations
import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "knowledge_hub.db"
ROOTS_PATH = BASE_DIR / "roots.json"


def load_roots() -> dict:
    if ROOTS_PATH.exists():
        return json.loads(ROOTS_PATH.read_text(encoding="utf-8")).get("roots", {})
    return {}


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=30.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn


def _migrate_v1_to_v1_1(conn: sqlite3.Connection) -> None:
    cols = {r["name"] for r in conn.execute("PRAGMA table_info(items)")}
    if cols:
        if "zheng_code" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN zheng_code TEXT DEFAULT ''")
        if "status" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN status TEXT NOT NULL DEFAULT 'active'")
        if "missing_at" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN missing_at TEXT DEFAULT ''")
        if "rights_status" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN rights_status TEXT NOT NULL DEFAULT 'local_only'")
        if "last_seen_at" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN last_seen_at TEXT DEFAULT ''")
        if "extractor_name" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN extractor_name TEXT DEFAULT 'none'")
        if "extract_status" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN extract_status TEXT DEFAULT 'pending'")
        if "text_chars" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN text_chars INTEGER DEFAULT 0")
        if "page_count" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN page_count INTEGER DEFAULT 0")
        if "extract_error" not in cols:
            conn.execute("ALTER TABLE items ADD COLUMN extract_error TEXT DEFAULT ''")
    sr_cols = {r["name"] for r in conn.execute("PRAGMA table_info(scan_runs)")}
    if sr_cols and "missing_files" not in sr_cols:
        conn.execute("ALTER TABLE scan_runs ADD COLUMN missing_files INTEGER DEFAULT 0")
    conn.commit()


def init_db(db_path: Path = DB_PATH) -> sqlite3.Connection:
    conn = get_connection(db_path)
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_kind TEXT NOT NULL DEFAULT 'local_file',
            storage_id TEXT NOT NULL,
            rel_path TEXT NOT NULL,
            filename TEXT NOT NULL,
            title TEXT NOT NULL,
            ext TEXT DEFAULT '',
            file_size INTEGER DEFAULT 0,
            mtime REAL DEFAULT 0,
            status TEXT NOT NULL DEFAULT 'active',          -- active | missing
            missing_at TEXT DEFAULT '',
            last_seen_at TEXT DEFAULT '',
            rights_status TEXT NOT NULL DEFAULT 'local_only', -- local_only | church_internal | public_ok | needs_review

            -- Classification (LCC + True Dewey + Zheng Code + Media Code)
            lcc_class TEXT NOT NULL DEFAULT 'Z',
            dewey_sub TEXT NOT NULL DEFAULT '000.00',
            zheng_code TEXT DEFAULT '',
            subject_path TEXT NOT NULL DEFAULT '',
            media_code TEXT NOT NULL DEFAULT 'OTH-BIN',
            media_type TEXT NOT NULL DEFAULT 'other',
            call_number TEXT NOT NULL DEFAULT '',

            -- Bibliographic / Hymnology Metadata
            hymnal_book TEXT DEFAULT '',
            author_lyric TEXT DEFAULT '',
            author_music TEXT DEFAULT '',
            translator TEXT DEFAULT '',
            publisher TEXT DEFAULT '',
            canonical_group TEXT DEFAULT '',

            -- External / YouTube / AI fields
            external_url TEXT DEFAULT '',
            timestamps_json TEXT DEFAULT '[]',
            summary TEXT DEFAULT '',
            ai_tags TEXT DEFAULT '',
            transcript_or_text TEXT DEFAULT '',
            ai_status TEXT NOT NULL DEFAULT 'auto_ruled',

            created_at TEXT DEFAULT (datetime('now','localtime')),
            updated_at TEXT DEFAULT (datetime('now','localtime')),
            UNIQUE(storage_id, rel_path)
        );
        """
    )
    _migrate_v1_to_v1_1(conn)

    conn.executescript(
        """
        CREATE INDEX IF NOT EXISTS idx_items_lcc ON items(lcc_class);
        CREATE INDEX IF NOT EXISTS idx_items_media ON items(media_type);
        CREATE INDEX IF NOT EXISTS idx_items_storage ON items(storage_id);
        CREATE INDEX IF NOT EXISTS idx_items_status ON items(status);
        CREATE INDEX IF NOT EXISTS idx_items_rights ON items(rights_status);
        CREATE INDEX IF NOT EXISTS idx_items_group ON items(canonical_group);

        CREATE VIRTUAL TABLE IF NOT EXISTS items_fts USING fts5(
            title,
            filename,
            subject_path,
            call_number,
            hymnal_book,
            author_lyric,
            author_music,
            publisher,
            summary,
            ai_tags,
            transcript_or_text,
            content='items',
            content_rowid='id',
            tokenize='unicode61'
        );

        CREATE TRIGGER IF NOT EXISTS items_ai AFTER INSERT ON items BEGIN
            INSERT INTO items_fts(
                rowid, title, filename, subject_path, call_number,
                hymnal_book, author_lyric, author_music, publisher,
                summary, ai_tags, transcript_or_text
            ) VALUES (
                new.id, new.title, new.filename, new.subject_path, new.call_number,
                new.hymnal_book, new.author_lyric, new.author_music, new.publisher,
                new.summary, new.ai_tags, new.transcript_or_text
            );
        END;

        CREATE TRIGGER IF NOT EXISTS items_ad AFTER DELETE ON items BEGIN
            INSERT INTO items_fts(
                items_fts, rowid, title, filename, subject_path, call_number,
                hymnal_book, author_lyric, author_music, publisher,
                summary, ai_tags, transcript_or_text
            ) VALUES (
                'delete', old.id, old.title, old.filename, old.subject_path, old.call_number,
                old.hymnal_book, old.author_lyric, old.author_music, old.publisher,
                old.summary, old.ai_tags, old.transcript_or_text
            );
        END;

        CREATE TRIGGER IF NOT EXISTS items_au AFTER UPDATE ON items BEGIN
            INSERT INTO items_fts(
                items_fts, rowid, title, filename, subject_path, call_number,
                hymnal_book, author_lyric, author_music, publisher,
                summary, ai_tags, transcript_or_text
            ) VALUES (
                'delete', old.id, old.title, old.filename, old.subject_path, old.call_number,
                old.hymnal_book, old.author_lyric, old.author_music, old.publisher,
                old.summary, old.ai_tags, old.transcript_or_text
            );
            INSERT INTO items_fts(
                rowid, title, filename, subject_path, call_number,
                hymnal_book, author_lyric, author_music, publisher,
                summary, ai_tags, transcript_or_text
            ) VALUES (
                new.id, new.title, new.filename, new.subject_path, new.call_number,
                new.hymnal_book, new.author_lyric, new.author_music, new.publisher,
                new.summary, new.ai_tags, new.transcript_or_text
            );
        END;

        CREATE TABLE IF NOT EXISTS youtube_watchlist (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            channel_id TEXT UNIQUE NOT NULL,
            channel_name TEXT NOT NULL,
            lcc_class TEXT NOT NULL DEFAULT 'M',
            dewey_sub TEXT NOT NULL DEFAULT '781.20',
            notes TEXT DEFAULT '',
            last_checked_at TEXT DEFAULT '',
            enabled INTEGER NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS ai_radar_staging (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            source_type TEXT DEFAULT 'web_article',
            suggested_lcc TEXT DEFAULT 'BV',
            suggested_dewey TEXT DEFAULT '782.27',
            summary TEXT DEFAULT '',
            discovered_from TEXT DEFAULT '',
            status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS scan_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            storage_id TEXT NOT NULL,
            scanned_files INTEGER DEFAULT 0,
            added_files INTEGER DEFAULT 0,
            updated_files INTEGER DEFAULT 0,
            skipped_files INTEGER DEFAULT 0,
            missing_files INTEGER DEFAULT 0,
            started_at TEXT DEFAULT (datetime('now','localtime')),
            finished_at TEXT DEFAULT ''
        );

        CREATE TABLE IF NOT EXISTS canonical_candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            group_key TEXT UNIQUE NOT NULL,
            canonical_title TEXT NOT NULL,
            zheng_code TEXT DEFAULT '',
            match_rule TEXT DEFAULT '',
            confidence TEXT DEFAULT 'medium',
            item_ids_json TEXT NOT NULL DEFAULT '[]',
            item_count INTEGER DEFAULT 0,
            status TEXT NOT NULL DEFAULT 'pending', -- pending | approved | rejected
            created_at TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS canonical_review_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id INTEGER NOT NULL,
            group_key TEXT NOT NULL,
            decision TEXT NOT NULL,
            prev_status TEXT DEFAULT '',
            confidence TEXT DEFAULT '',
            zheng_code TEXT DEFAULT '',
            note TEXT DEFAULT '',
            created_at TEXT DEFAULT (datetime('now','localtime'))
        );
        """
    )
    conn.commit()
    return conn
