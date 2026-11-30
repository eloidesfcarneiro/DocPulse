"""DocPulse AI Service — ponto de entrada da aplicação FastAPI."""

from fastapi import FastAPI

from app.api.routes import router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    docs_url="/docs",
    openapi_url="/openapi.json",
)

app.include_router(router, prefix="/api/v1")


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    """Health check simples usado por orquestradores e balanceadores."""
    return {"status": "ok"}
