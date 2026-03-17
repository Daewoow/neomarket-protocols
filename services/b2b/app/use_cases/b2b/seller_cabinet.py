from uuid import UUID
from app.domain.b2b.repositories import B2BRepository
from app.domain.b2b.models import ProductCreateDTO, ProductResponseDTO, SkuCreateDTO

class B2BInteractor:
    def __init__(self, repo: B2BRepository):
        self.repo = repo

    async def create_product(self, dto: ProductCreateDTO) -> ProductResponseDTO:
        return await self.repo.create_product(dto)

    async def get_product(self, product_id: UUID) -> ProductResponseDTO | None:
        return await self.repo.get_product(product_id)

    async def create_sku(self, dto: SkuCreateDTO) -> UUID:
        return await self.repo.create_sku(dto)
