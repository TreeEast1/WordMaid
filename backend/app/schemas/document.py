from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, Field


class UploadedDocument(BaseModel):
    document_id: str
    filename: str
    extension: str
    original_path: str
    stored_path: str
    doc_conversion_required: bool = False


class ParseSummary(BaseModel):
    paragraphs: int
    headings: int
    tables: int
    sections: int
    images: int
    has_toc: bool
    detected_regions: list[str]


class ParseResponse(BaseModel):
    document_id: str
    filename: str
    summary: ParseSummary
    structure: dict[str, Any]


class DiagnosisIssue(BaseModel):
    type: str
    location: str
    expected: str
    actual: str
    severity: str
    suggestion: str


class DiagnosisSummary(BaseModel):
    total_issues: int
    severity: dict[str, int]


class DiagnosisResponse(BaseModel):
    document_id: str
    template_id: Optional[str] = None
    summary: DiagnosisSummary
    issues: list[DiagnosisIssue]
    stats: dict[str, Any] = Field(default_factory=dict)


class RepairRequest(BaseModel):
    template_id: Optional[str] = None
    rules: Optional[dict[str, Any]] = None


class RepairResponse(BaseModel):
    document_id: str
    output_document: str
    diagnosis_report: str
    change_log: str
    applied_rules: dict[str, Any]


class TaskLog(BaseModel):
    id: str
    document_id: str
    type: str
    status: str
    detail: dict[str, Any]
    created_at: str
