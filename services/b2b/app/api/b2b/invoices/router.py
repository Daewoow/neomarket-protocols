from fastapi import APIRouter

router = APIRouter()

@router.post("/invoices", tags=["Invoices"])
async def create_invoice(data: dict):
    return {"status": "created"}

@router.post("/invoices/accept", tags=["Invoices"])
async def accept_invoice(data: dict):
    return {"status": "accepted"}
