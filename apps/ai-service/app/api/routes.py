"""Rotas da API do AI Service."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def root() -> dict[str, str]:
    return {"service": "ai-service", "status": "ok"}
