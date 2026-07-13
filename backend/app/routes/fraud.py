from fastapi import APIRouter, HTTPException

from app.services.fraud_service import fraud_insights

router = APIRouter(
    prefix="/fraud",
    tags=["Fraud Insights"]
)


@router.get("/{customer_id}")
def get_fraud(customer_id: int):

    result = fraud_insights(customer_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return result