from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, Field


class TemplateBase(BaseModel):
    name: str
    description: str = ""
    category: str
    is_default: bool = False
    applicable_scenarios: list[str] = Field(default_factory=list)
    rules: dict[str, Any]


class TemplateCreate(TemplateBase):
    id: Optional[str] = None


class TemplateUpdate(TemplateBase):
    pass


class TemplateRead(TemplateBase):
    id: str
    created_at: str
    updated_at: str
