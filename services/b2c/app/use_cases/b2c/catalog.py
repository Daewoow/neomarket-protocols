from uuid import UUID
from typing import List
from app.domain.b2c.repositories import B2CCatalogRepository
from app.domain.b2c.models import SkuShortDTO, SkuDetailDTO, ProductShortDTO

class CatalogInteractor:
    def __init__(self, repo: B2CCatalogRepository):
        self.repo = repo

    async def list_product_skus(self, product_id: UUID) -> List[SkuShortDTO]:
        return await self.repo.get_product_skus(product_id)

    async def get_sku(self, product_id: UUID, sku_id: UUID) -> SkuDetailDTO | None:
        return await self.repo.get_sku_details(product_id=product_id, sku_id=sku_id)

    async def get_products(self, limit: int = 10, offset: int = 0) -> List[ProductShortDTO]:
        return await self.repo.get_products(limit=limit, offset=offset)
