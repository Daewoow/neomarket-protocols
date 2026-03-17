from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from typing import List

from app.domain.b2c.repositories import B2CCatalogRepository
from app.domain.b2c.models import SkuShortDTO, SkuDetailDTO, ProductShortDTO, SkuImage, SkuCharacteristic
from shared.infrastructure.db.models import Product, SKU, SKUImage, SKUCharacteristic

class PostgresB2CCatalogRepository(B2CCatalogRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_product_skus(self, product_id: UUID) -> List[SkuShortDTO]:
        stmt = select(SKU).where(SKU.product_id == product_id)
        result = await self.session.execute(stmt)
        skus = result.scalars().all()

        res = []
        for sku in skus:
            image = sku.images[0] if sku.images else None
            res.append(
                SkuShortDTO(
                    id=sku.id,
                    name=sku.name,
                    price=sku.price,
                    image=SkuImage(url=image.url, order=image.ordering) if image else None
                )
            )
        return res

    async def get_sku_details(self, product_id: UUID, sku_id: UUID) -> SkuDetailDTO | None:
        stmt = select(SKU).where(SKU.product_id == product_id, SKU.id == sku_id)
        result = await self.session.execute(stmt)
        sku = result.scalars().first()
        
        if not sku:
            return None

        return SkuDetailDTO(
            id=sku.id,
            name=sku.name,
            price=sku.price,
            quantity=sku.quantity,
            characteristics=[
                SkuCharacteristic(name=ch.name, value=ch.value) for ch in sku.characteristics
            ],
            images=[
                SkuImage(url=img.url, order=img.ordering) for img in sku.images
            ]
        )

    async def get_products(self, limit: int, offset: int) -> List[ProductShortDTO]:
        stmt = select(Product).offset(offset).limit(limit)
        result = await self.session.execute(stmt)
        products = result.scalars().all()

        res = []
        for p in products:
            min_price = min((sku.price for sku in p.skus), default=0.0)
            res.append(
                ProductShortDTO(
                    id=p.id,
                    title=p.title,
                    description=p.description,
                    min_price=min_price
                )
            )
        return res
