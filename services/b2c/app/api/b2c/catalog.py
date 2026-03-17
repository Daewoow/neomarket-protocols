from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.domain.b2c.models import SkuShortDTO, SkuDetailDTO, ProductShortDTO
from app.use_cases.b2c.catalog import CatalogInteractor
from app.infrastructure.b2c.postgres_repository import PostgresB2CCatalogRepository
from shared.infrastructure.db.session import get_db_session

router = APIRouter()

def get_catalog_use_case(session: AsyncSession = Depends(get_db_session)):
    repo = PostgresB2CCatalogRepository(session)
    return CatalogInteractor(repo=repo)


@router.get("/products", response_model=List[ProductShortDTO], tags=["Каталог"])
async def list_products(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    use_case: CatalogInteractor = Depends(get_catalog_use_case)
):
    return await use_case.get_products(limit=limit, offset=offset)

@router.get("/products/{id}", tags=["Каталог"])
async def get_product(id: UUID):
    return {"id": id, "title": "Test product"}

@router.get("/products/{id}/similar", tags=["Рекомендации"])
async def get_similar_products(id: UUID):
    return []

@router.get("/products/{product_id}/skus", response_model=List[SkuShortDTO], tags=["Каталог"])
async def list_product_skus(product_id: UUID, use_case: CatalogInteractor = Depends(get_catalog_use_case)):
    return await use_case.list_product_skus(product_id)

@router.get("/products/{product_id}/skus/{sku_id}", response_model=SkuDetailDTO, tags=["Каталог"])
async def get_sku_details(
    product_id: UUID, 
    sku_id: UUID, 
    use_case: CatalogInteractor = Depends(get_catalog_use_case)
):
    sku = await use_case.get_sku(product_id=product_id, sku_id=sku_id)
    if not sku:
        raise HTTPException(status_code=404, detail="SKU or Product not found")
    return sku

@router.get("/categories", tags=["Каталог"])
async def get_categories():
    return []

@router.get("/categories/{id}", tags=["Каталог"])
async def get_category(id: UUID):
    return {"id": id, "name": "Test Category"}

@router.get("/categories/{id}/filters", tags=["Каталог"])
async def get_category_filters(id: UUID):
    return []

@router.get("/catalog/facets", tags=["Каталог"])
async def get_catalog_facets():
    return []

@router.get("/breadcrumbs", tags=["Каталог"])
async def get_breadcrumbs():
    return []
