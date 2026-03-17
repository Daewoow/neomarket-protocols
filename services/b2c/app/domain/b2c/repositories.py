from typing import List
from uuid import UUID
from abc import ABC, abstractmethod
from app.domain.b2c.models import SkuShortDTO, SkuDetailDTO, ProductShortDTO

class B2CCatalogRepository(ABC):
    @abstractmethod
    async def get_product_skus(self, product_id: UUID) -> List[SkuShortDTO]:
        pass

    @abstractmethod
    async def get_sku_details(self, product_id: UUID, sku_id: UUID) -> SkuDetailDTO | None:
        pass

    @abstractmethod
    async def get_products(self, limit: int, offset: int) -> List[ProductShortDTO]:
        pass
