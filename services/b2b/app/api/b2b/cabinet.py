from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from shared.infrastructure.db.session import get_db_session
from app.infrastructure.b2b.postgres_repository import PostgresB2BRepository
from app.use_cases.b2b.seller_cabinet import B2BInteractor
from app.domain.b2b.models import ProductCreateDTO, ProductResponseDTO, SkuCreateDTO

router = APIRouter()

def get_b2b_use_case(session: AsyncSession = Depends(get_db_session)):
    repo = PostgresB2BRepository(session)
    return B2BInteractor(repo=repo)


@router.post("/products", response_model=ProductResponseDTO, tags=["Products"])
async def create_product(
    data: ProductCreateDTO,
    use_case: B2BInteractor = Depends(get_b2b_use_case)
):
    return await use_case.create_product(data)

@router.get("/products/{product_id}", response_model=ProductResponseDTO, tags=["Products"])
async def get_product(
    product_id: UUID,
    use_case: B2BInteractor = Depends(get_b2b_use_case)
):
    prod = await use_case.get_product(product_id)
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")
    return prod

@router.put("/products/{product_id}", tags=["Products"])
async def update_product(
    product_id: UUID, data: dict
):
    return {"status": "updated", "product_id": product_id}

@router.post("/skus", response_model=UUID, tags=["SKU"])
async def create_sku(
    data: SkuCreateDTO,
    use_case: B2BInteractor = Depends(get_b2b_use_case)
):
    return await use_case.create_sku(data)

@router.put("/skus", tags=["SKU"])
async def update_sku(data: dict):
    return {"status": "updated"}
