import json
import shutil
from pathlib import Path
from typing import Any
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import settings


def ensure_directories() -> None:
    for directory in (
        settings.UPLOAD_DIR,
        settings.OUTPUT_DIR,
        settings.BACKUP_DIR,
        settings.LOG_DIR,
        settings.TEMPLATE_DIR,
    ):
        Path(directory).mkdir(parents=True, exist_ok=True)


def save_upload(file: UploadFile) -> dict[str, str]:
    extension = Path(file.filename or "").suffix.lower()
    document_id = uuid4().hex
    stored_name = f"{document_id}{extension}"
    destination = Path(settings.UPLOAD_DIR) / stored_name
    with destination.open("wb") as handle:
        shutil.copyfileobj(file.file, handle)
    return {
        "document_id": document_id,
        "stored_path": str(destination),
        "original_filename": file.filename or stored_name,
        "extension": extension,
    }


def backup_file(document_id: str, source_path: str) -> str:
    destination = Path(settings.BACKUP_DIR) / f"{document_id}.backup.docx"
    shutil.copy2(source_path, destination)
    return str(destination)


def write_json_output(document_id: str, suffix: str, payload: dict[str, Any]) -> str:
    destination = Path(settings.OUTPUT_DIR) / f"{document_id}.{suffix}.json"
    destination.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(destination)


def write_text_output(document_id: str, suffix: str, content: str) -> str:
    destination = Path(settings.LOG_DIR) / f"{document_id}.{suffix}.log"
    destination.write_text(content, encoding="utf-8")
    return str(destination)
