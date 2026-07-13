from fastapi import APIRouter, HTTPException
from app.services.copilot_service import get_customer_profile

router = APIRouter(
    prefix="/copilot",
    tags=["RM Copilot"]
)


@router.get("/customer/{customer_id}")
def get_copilot(customer_id: int):

    customer = get_customer_profile(customer_id)

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer