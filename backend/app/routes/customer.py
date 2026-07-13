from fastapi import APIRouter
from app.database import users_collection

router = APIRouter()

@router.get("/customer/{customer_id}")
def get_customer(customer_id: int):

    customer = users_collection.find_one(
        {"id": customer_id},
        {"_id": 0}
    )

    if customer is None:
        return {
            "message": "Customer not found"
        }

    return customer