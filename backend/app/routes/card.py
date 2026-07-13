from fastapi import APIRouter
from app.database import cards_collection

router = APIRouter()

@router.get("/customer/{customer_id}/cards")
def get_customer_cards(customer_id: int):

    cards = list(
        cards_collection.find(
            {"client_id": customer_id},
            {"_id": 0}
        )
    )

    return {
        "customer_id": customer_id,
        "total_cards": len(cards),
        "cards": cards
    }