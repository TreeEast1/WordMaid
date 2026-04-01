from fastapi import APIRouter, HTTPException

from app.schemas.common import MessageResponse
from app.schemas.template import TemplateCreate, TemplateRead, TemplateUpdate
from app.services.template_service import TemplateService

router = APIRouter(prefix="/templates", tags=["templates"])
service = TemplateService()


@router.get("", response_model=list[TemplateRead])
def list_templates():
    return service.list_templates()


@router.get("/{template_id}", response_model=TemplateRead)
def get_template(template_id: str):
    template = service.get_template(template_id)
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")
    return template


@router.post("", response_model=TemplateRead)
def create_template(payload: TemplateCreate):
    return service.create_template(payload.model_dump())


@router.put("/{template_id}", response_model=TemplateRead)
def update_template(template_id: str, payload: TemplateUpdate):
    try:
        return service.update_template(template_id, payload.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.delete("/{template_id}", response_model=MessageResponse)
def delete_template(template_id: str):
    service.delete_template(template_id)
    return {"message": "Template deleted"}
