import sqlite3
from datetime import datetime, timezone


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def connect(path: str = "agent_memory.db") -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY,
            owner_id TEXT NOT NULL,
            namespace TEXT NOT NULL,
            memory_key TEXT NOT NULL,
            value TEXT NOT NULL,
            source_ref TEXT NOT NULL,
            created_at TEXT NOT NULL,
            valid_from TEXT NOT NULL,
            expires_at TEXT,
            superseded_at TEXT,
            supersedes_id INTEGER REFERENCES memories(id)
        )
    """)
    db.execute("""
        CREATE INDEX IF NOT EXISTS memory_lookup
        ON memories(owner_id, namespace, memory_key, superseded_at)
    """)
    return db


def update_preference(db, *, owner_id, namespace, key, value, source_ref):
    """Supersede the current value and insert the newly observed preference."""
    timestamp = now_iso()
    with db:
        current = db.execute("""
            SELECT id FROM memories
            WHERE owner_id = ? AND namespace = ? AND memory_key = ?
              AND superseded_at IS NULL
            ORDER BY created_at DESC LIMIT 1
        """, (owner_id, namespace, key)).fetchone()

        previous_id = current["id"] if current else None
        if previous_id is not None:
            db.execute(
                "UPDATE memories SET superseded_at = ? WHERE id = ? AND owner_id = ?",
                (timestamp, previous_id, owner_id),
            )

        db.execute("""
            INSERT INTO memories (
                owner_id, namespace, memory_key, value, source_ref,
                created_at, valid_from, supersedes_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (owner_id, namespace, key, value, source_ref,
              timestamp, timestamp, previous_id))


def get_preference(db, *, owner_id, namespace, key):
    """Read only the active record inside the caller's scope."""
    return db.execute("""
        SELECT value, source_ref, created_at, expires_at
        FROM memories
        WHERE owner_id = ? AND namespace = ? AND memory_key = ?
          AND superseded_at IS NULL
          AND (expires_at IS NULL OR expires_at > ?)
        ORDER BY created_at DESC LIMIT 1
    """, (owner_id, namespace, key, now_iso())).fetchone()


def delete_preference(db, *, owner_id, namespace, key):
    """Delete within the authenticated owner's scope."""
    with db:
        db.execute("""
            DELETE FROM memories
            WHERE owner_id = ? AND namespace = ? AND memory_key = ?
        """, (owner_id, namespace, key))
