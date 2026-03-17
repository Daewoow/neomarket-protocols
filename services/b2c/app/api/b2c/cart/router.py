from uuid import UUID
from fastapi import APIRouter

router = APIRouter()
root_router = APIRouter()

@router.get("/favorites", tags=["Избранное"])
async def get_favorites(limit: int = 20, offset: int = 0):
    return {"items": [], "total": 0}

@router.post("/favorites/{product_id}", tags=["Избранное"])
async def add_favorite(product_id: UUID, user_id: UUID):
    return {"product_id": product_id, "user_id": user_id, "message": "Added to favorites"}

@router.delete("/favorites/{product_id}", tags=["Избранное"])
async def remove_favorite(product_id: UUID, user_id: UUID):
    return {"status": "ok"}

@router.post("/favorites/{product_id}/subscribe", tags=["Подписка"])
async def subscribe_favorite(product_id: UUID, user_id: UUID):
    return {"status": "subscribed"}

@router.get("/cart", tags=["Корзина"])
async def get_cart():
    return {"items": []}

@router.delete("/cart", tags=["Корзина"])
async def clear_cart():
    return {"status": "cleared"}

@router.post("/cart/items", tags=["Корзина"])
async def add_cart_item(data: dict):
    return {"status": "added", "item": data}

@router.get("/cart/items/{item_id}", tags=["Корзина"])
async def get_cart_item(item_id: UUID):
    return {"item_id": item_id}

@router.put("/cart/items/{item_id}", tags=["Корзина"])
async def update_cart_item(item_id: UUID, data: dict):
    return {"status": "updated", "item_id": item_id}

@router.delete("/cart/items/{item_id}", tags=["Корзина"])
async def remove_cart_item(item_id: UUID):
    return {"status": "removed"}

@root_router.get("/cart/validate", tags=["Корзина"])
async def validate_cart():
    return {"valid": True}
