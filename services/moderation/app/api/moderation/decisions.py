from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from shared.infrastructure.db.session import get_db_session
from app.infrastructure.moderation.postgres_repository import PostgresModerationRepository
from app.use_cases.moderation.queue import ModerationInteractor
from app.domain.moderation.models import ProductModerationDTO, ModerationDecisionDTO

router = APIRouter()

def get_moderation_use_case(session: AsyncSession = Depends(get_db_session)):
    repo = PostgresModerationRepository(session)
    return ModerationInteractor(repo=repo)


@router.post("/product-moderation/get-next", response_model=ProductModerationDTO, tags=["Queue"])
async def get_next_product(use_case: ModerationInteractor = Depends(get_moderation_use_case)):
    product = await use_case.get_next_product()
    if not product:
        from fastapi.responses import Response
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    return product

@router.post("/products/{id}/approve", tags=["Decisions"])
async def approve_product(id: UUID, use_case: ModerationInteractor = Depends(get_moderation_use_case)):
    success = await use_case.approve(id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found or not in queue")
    return {"status": "ok", "message": "Product approved"}

@router.post("/products/{id}/decline", tags=["Decisions"])
async def decline_product(id: UUID, data: ModerationDecisionDTO, use_case: ModerationInteractor = Depends(get_moderation_use_case)):
    success = await use_case.decline(id, reason=data.reason or "No reason provided")
    if not success:
        raise HTTPException(status_code=404, detail="Product not found or not in queue")
    return {"status": "ok", "message": "Product blocked"}

@router.get("/product-blocking-reasons", tags=["Reference"])
async def get_blocking_reasons():
    return [
        {"code": "INCORRECT_PHOTO", "message": "Некорректное фото"},
        {"code": "PROHIBITED_ITEM", "message": "Запрещенный товар"},
        {"code": "SPAM", "message": "Спам/Дубликат"}
    ]
