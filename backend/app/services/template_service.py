from __future__ import annotations

import json
from pathlib import Path
from typing import Optional
from uuid import uuid4

from app.core.config import settings
from app.core.database import fetch_all_templates, fetch_template, now_iso, upsert_template, delete_template
from app.rules.defaults import DEFAULT_RULES


class TemplateService:
    def seed_builtin_templates(self) -> None:
        if fetch_all_templates():
            return
        for path in Path(settings.TEMPLATE_DIR).glob("*.json"):
            payload = json.loads(path.read_text(encoding="utf-8"))
            payload.setdefault("id", path.stem)
            payload.setdefault("created_at", now_iso())
            payload.setdefault("updated_at", now_iso())
            payload.setdefault("rules", DEFAULT_RULES)
            upsert_template(payload)

    def list_templates(self) -> list[dict]:
        return fetch_all_templates()

    def get_template(self, template_id: str) -> Optional[dict]:
        return fetch_template(template_id)

    def create_template(self, payload: dict) -> dict:
        record = {
            **payload,
            "id": payload.get("id") or uuid4().hex,
            "created_at": now_iso(),
            "updated_at": now_iso(),
        }
        upsert_template(record)
        return record

    def update_template(self, template_id: str, payload: dict) -> dict:
        current = fetch_template(template_id)
        if not current:
            raise ValueError("Template not found")
        record = {
            **current,
            **payload,
            "id": template_id,
            "created_at": current["created_at"],
            "updated_at": now_iso(),
        }
        upsert_template(record)
        return record

    def delete_template(self, template_id: str) -> None:
        delete_template(template_id)
