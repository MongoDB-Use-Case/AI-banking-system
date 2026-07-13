from fastapi import APIRouter
from app.database import cards_collection, transactions_collection

router = APIRouter()


@router.get("/customer/{customer_id}/transactions")
def get_customer_transactions(customer_id: int):

    # Get all cards for the customer
    cards = list(
        cards_collection.find(
            {"client_id": customer_id},
            {"_id": 0, "id": 1}
        )
    )

    card_ids = [card["id"] for card in cards]

    # Get latest 20 transactions
    transactions = list(
        transactions_collection.find(
            {"card_id": {"$in": card_ids}},
            {"_id": 0}
        ).sort("date", -1).limit(20)
    )

    return {
        "customer_id": customer_id,
        "cards": card_ids,
        "total_transactions_returned": len(transactions),
        "transactions": transactions
    }