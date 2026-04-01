from __future__ import annotations

from pathlib import Path
from typing import Any, Optional
from uuid import uuid4

from fastapi import HTTPException, UploadFile

from app.core.config import settings
from app.core.database import log_task
from app.parsers.docx_parser import DocxParser
from app.rules.engine import RuleEngine
from app.services.template_service import TemplateService
from app.utils.files import backup_file, save_upload, write_json_output, write_text_output


class DocumentService:
    def __init__(self) -> None:
        self.parser = DocxParser()
        self.rule_engine = RuleEngine()
        self.template_service = TemplateService()

    def upload(self, file: UploadFile) -> dict[str, Any]:
        extension = Path(file.filename or "").suffix.lower()
        if extension not in settings.ALLOWED_EXTENSIONS:
            raise HTTPException(status_code=400, detail="Only .docx and .doc files are supported.")
        saved = save_upload(file)
        payload = {
            "document_id": saved["document_id"],
            "filename": saved["original_filename"],
            "extension": extension,
            "original_path": saved["stored_path"],
            "stored_path": saved["stored_path"],
            "doc_conversion_required": extension == ".doc",
        }
        log_task(uuid4().hex, saved["document_id"], "upload", "success", payload)
        return payload

    def parse(self, document_id: str) -> dict[str, Any]:
        document_path = self._resolve_document_path(document_id)
        if document_path.suffix == ".doc":
            raise HTTPException(
                status_code=400,
                detail="Current MVP focuses on .docx. Please convert .doc using LibreOffice headless or Word Save As.",
            )
        parsed = self.parser.parse(str(document_path))
        payload = {"document_id": document_id, "filename": document_path.name, **parsed}
        log_task(uuid4().hex, document_id, "parse", "success", payload["summary"])
        return payload

    def diagnose(self, document_id: str, template_id: Optional[str], rules: Optional[dict[str, Any]]) -> dict[str, Any]:
        document_path = self._resolve_document_path(document_id)
        merged_rules = self._resolve_rules(template_id, rules)
        result = self.rule_engine.diagnose(str(document_path), merged_rules)
        payload = {"document_id": document_id, "template_id": template_id, **result}
        log_task(uuid4().hex, document_id, "diagnose", "success", payload["summary"])
        return payload

    def repair(self, document_id: str, template_id: Optional[str], rules: Optional[dict[str, Any]]) -> dict[str, Any]:
        document_path = self._resolve_document_path(document_id)
        merged_rules = self._resolve_rules(template_id, rules)
        backup_file(document_id, str(document_path))
        output_path = Path(settings.OUTPUT_DIR) / f"{document_id}.fixed.docx"
        changes = self.rule_engine.repair(str(document_path), str(output_path), merged_rules)
        diagnosis = self.rule_engine.diagnose(str(output_path), merged_rules)
        diagnosis_path = write_json_output(document_id, "diagnosis", diagnosis)
        change_log_path = write_text_output(document_id, "changes", "\n".join(changes) or "No changes applied.")
        payload = {
            "document_id": document_id,
            "output_document": str(output_path),
            "diagnosis_report": diagnosis_path,
            "change_log": change_log_path,
            "applied_rules": merged_rules,
        }
        log_task(uuid4().hex, document_id, "repair", "success", {"output_document": str(output_path), "changes": len(changes)})
        return payload

    def task_logs(self, document_id: Optional[str]) -> list[dict[str, Any]]:
        from app.core.database import fetch_tasks

        return fetch_tasks(document_id=document_id)

    def _resolve_document_path(self, document_id: str) -> Path:
        matches = list(Path(settings.UPLOAD_DIR).glob(f"{document_id}.*"))
        if not matches:
            raise HTTPException(status_code=404, detail="Document not found.")
        return matches[0]

    def _resolve_rules(self, template_id: Optional[str], rules: Optional[dict[str, Any]]) -> dict[str, Any]:
        template_rules = None
        if template_id:
            template = self.template_service.get_template(template_id)
            if not template:
                raise HTTPException(status_code=404, detail="Template not found.")
            template_rules = template["rules"]
        return self.rule_engine.merge_rules(template_rules or rules or {})
