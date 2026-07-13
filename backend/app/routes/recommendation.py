from fastapi import APIRouter, HTTPException

from app.services.recommendation_engine import recommend_products

router = APIRouter(
    prefix="/recommendation",
    tags=["Product Recommendation"]
)


@router.get("/{customer_id}")
def get_recommendation(customer_id: int):

    result = recommend_products(customer_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return result