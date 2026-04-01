from __future__ import annotations

from pathlib import Path
from typing import Optional

from fastapi import APIRouter, File, Query, UploadFile
from fastapi.responses import FileResponse

from app.schemas.document import DiagnosisResponse, ParseResponse, RepairRequest, RepairResponse, TaskLog, UploadedDocument
from app.services.document_service import DocumentService

router = APIRouter(prefix="/documents", tags=["documents"])
service = DocumentService()


@router.post("/upload", response_model=UploadedDocument)
async def upload_document(file: UploadFile = File(...)):
    return service.upload(file)


@router.get("/{document_id}/parse", response_model=ParseResponse)
def parse_document(document_id: str):
    return service.parse(document_id)


@router.post("/{document_id}/diagnose", response_model=DiagnosisResponse)
def diagnose_document(document_id: str, payload: RepairRequest):
    return service.diagnose(document_id, payload.template_id, payload.rules)


@router.post("/{document_id}/repair", response_model=RepairResponse)
def repair_document(document_id: str, payload: RepairRequest):
    return service.repair(document_id, payload.template_id, payload.rules)


@router.get("/{document_id}/download")
def download_document(document_id: str, kind: str = Query("fixed")):
    suffix_map = {
        "fixed": ".fixed.docx",
        "diagnosis": ".diagnosis.json",
        "changes": ".changes.log",
    }
    suffix = suffix_map.get(kind)
    if not suffix:
        raise ValueError("Unsupported download kind")
    from app.core.config import settings

    base_dir = settings.OUTPUT_DIR if kind != "changes" else settings.LOG_DIR
    path = Path(base_dir) / f"{document_id}{suffix}"
    return FileResponse(path=path, filename=path.name)


@router.get("/tasks/logs", response_model=list[TaskLog])
def list_task_logs(document_id: Optional[str] = None):
    return service.task_logs(document_id)
