from uuid import UUID
from abc import ABC, abstractmethod
from typing import Optional
from app.domain.b2b.models import ProductCreateDTO, ProductResponseDTO, SkuCreateDTO

class B2BRepository(ABC):
    @abstractmethod
    async def create_product(self, product: ProductCreateDTO) -> ProductResponseDTO:
        pass

    @abstractmethod
    async def get_product(self, product_id: UUID) -> Optional[ProductResponseDTO]:
        pass

    @abstractmethod
    async def create_sku(self, sku: SkuCreateDTO) -> UUID:
        pass
