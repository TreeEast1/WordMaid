from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import settings
from app.core.database import ensure_db
from app.services.template_service import TemplateService
from app.utils.files import ensure_directories


@asynccontextmanager
async def lifespan(_: FastAPI):
    ensure_directories()
    ensure_db()
    TemplateService().seed_builtin_templates()
    yield


app = FastAPI(title=settings.APP_NAME, version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "ok", "app": settings.APP_NAME}


app.include_router(api_router, prefix=settings.API_PREFIX)
