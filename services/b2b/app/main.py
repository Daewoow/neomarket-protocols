from fastapi import FastAPI
from app.api.b2b.cabinet import router as b2b_cabinet_router
from app.api.b2b.invoices.router import router as b2b_invoices_router

app = FastAPI(
    title="NeoMarket API - B2B Tracker",
    description="Seller Cabinet microservice.",
    version="1.0.0"
)

app.include_router(b2b_cabinet_router, prefix="/api/v1")
app.include_router(b2b_invoices_router, prefix="/api/v1")
