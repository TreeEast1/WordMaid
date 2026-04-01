from fastapi import APIRouter

from app.api.routes.documents import router as documents_router
from app.api.routes.templates import router as templates_router

api_router = APIRouter()
api_router.include_router(documents_router)
api_router.include_router(templates_router)
