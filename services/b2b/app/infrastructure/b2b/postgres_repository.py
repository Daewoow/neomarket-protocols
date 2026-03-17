from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.domain.b2b.repositories import B2BRepository
from app.domain.b2b.models import ProductCreateDTO, ProductResponseDTO, SkuCreateDTO
from shared.infrastructure.db.models import Product, SKU

class PostgresB2BRepository(B2BRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_product(self, data: ProductCreateDTO) -> ProductResponseDTO:
        db_product = Product(
            title=data.title,
            description=data.description,
            category_id=data.category_id
        )
        self.session.add(db_product)
        await self.session.commit()
        await self.session.refresh(db_product)

        return ProductResponseDTO(
            id=db_product.id,
            title=db_product.title,
            description=db_product.description,
            status=db_product.status.value
        )

    async def get_product(self, product_id: UUID) -> ProductResponseDTO | None:
        stmt = select(Product).where(Product.id == product_id)
        result = await self.session.execute(stmt)
        db_product = result.scalars().first()
        if not db_product:
            return None
        
        return ProductResponseDTO(
            id=db_product.id,
            title=db_product.title,
            description=db_product.description,
            status=db_product.status.value
        )

    async def create_sku(self, data: SkuCreateDTO) -> UUID:
        db_sku = SKU(
            product_id=data.product_id,
            name=data.name,
            price=data.price,
            quantity=data.quantity
        )
        self.session.add(db_sku)
        await self.session.commit()
        await self.session.refresh(db_sku)
        return db_sku.id
