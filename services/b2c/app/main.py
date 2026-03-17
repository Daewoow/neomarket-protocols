from fastapi import FastAPI
from app.api.b2c.catalog import router as b2c_catalog_router
from app.api.b2c.cart.router import router as b2c_cart_router

app = FastAPI(
    title="NeoMarket API - B2C Application",
    description="Client catalog and cart endpoints.",
    version="1.0.0"
)

app.include_router(b2c_catalog_router, prefix="/api/v1")
app.include_router(b2c_cart_router, prefix="/api/v1")
