from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable, Optional

from app.core.config import settings


def ensure_db() -> None:
    Path(settings.DATA_DIR).mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(settings.DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS templates (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                description TEXT,
                category TEXT NOT NULL,
                is_default INTEGER NOT NULL DEFAULT 0,
                applicable_scenarios TEXT NOT NULL,
                rules_json TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL,
                type TEXT NOT NULL,
                status TEXT NOT NULL,
                detail_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


@contextmanager
def get_conn() -> Iterable[sqlite3.Connection]:
    conn = sqlite3.connect(settings.DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def now_iso() -> str:
    return datetime.utcnow().isoformat()


def upsert_template(payload: dict[str, Any]) -> None:
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO templates (
                id, name, description, category, is_default,
                applicable_scenarios, rules_json, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,
                description=excluded.description,
                category=excluded.category,
                is_default=excluded.is_default,
                applicable_scenarios=excluded.applicable_scenarios,
                rules_json=excluded.rules_json,
                updated_at=excluded.updated_at
            """,
            (
                payload["id"],
                payload["name"],
                payload.get("description", ""),
                payload["category"],
                1 if payload.get("is_default") else 0,
                json.dumps(payload.get("applicable_scenarios", []), ensure_ascii=False),
                json.dumps(payload["rules"], ensure_ascii=False),
                payload["created_at"],
                payload["updated_at"],
            ),
        )
        conn.commit()


def fetch_all_templates() -> list[dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM templates ORDER BY is_default DESC, name ASC").fetchall()
    return [_template_row_to_dict(row) for row in rows]


def fetch_template(template_id: str) -> Optional[dict[str, Any]]:
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM templates WHERE id = ?", (template_id,)).fetchone()
    return _template_row_to_dict(row) if row else None


def delete_template(template_id: str) -> None:
    with get_conn() as conn:
        conn.execute("DELETE FROM templates WHERE id = ?", (template_id,))
        conn.commit()


def log_task(task_id: str, document_id: str, task_type: str, status: str, detail: dict[str, Any]) -> None:
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO tasks (id, document_id, type, status, detail_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (task_id, document_id, task_type, status, json.dumps(detail, ensure_ascii=False), now_iso()),
        )
        conn.commit()


def fetch_tasks(document_id: Optional[str] = None) -> list[dict[str, Any]]:
    query = "SELECT * FROM tasks"
    params: tuple[Any, ...] = ()
    if document_id:
        query += " WHERE document_id = ?"
        params = (document_id,)
    query += " ORDER BY created_at DESC"
    with get_conn() as conn:
        rows = conn.execute(query, params).fetchall()
    return [
        {
            "id": row["id"],
            "document_id": row["document_id"],
            "type": row["type"],
            "status": row["status"],
            "detail": json.loads(row["detail_json"]),
            "created_at": row["created_at"],
        }
        for row in rows
    ]


def _template_row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "name": row["name"],
        "description": row["description"],
        "category": row["category"],
        "is_default": bool(row["is_default"]),
        "applicable_scenarios": json.loads(row["applicable_scenarios"]),
        "rules": json.loads(row["rules_json"]),
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }
