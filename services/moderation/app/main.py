from fastapi import FastAPI
from app.api.moderation.decisions import router as moderation_router

app = FastAPI(
    title="NeoMarket API - Moderation Dashboard",
    description="Backoffice product moderation endpoints.",
    version="1.0.0"
)

app.include_router(moderation_router, prefix="/api/v1")
