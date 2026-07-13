from fastapi import APIRouter
from app.database import (
    users_collection,
    cards_collection,
    transactions_collection
)

from app.services.analytics import (
    total_spending,
    average_transaction,
    online_transaction_count,
    chip_transaction_count,
    swipe_transaction_count,
    top_merchant,
    top_mcc,
    total_credit_limit
)

router = APIRouter()


def get_customer_summary(customer_id: int):
    """
    Internal function used by both the API
    and the AI summary service.
    """

    customer = users_collection.find_one(
        {"id": customer_id},
        {"_id": 0}
    )

    if customer is None:
        return None

    cards = list(
        cards_collection.find(
            {"client_id": customer_id},
            {"_id": 0}
        )
    )

    card_ids = [card["id"] for card in cards]

    # All transactions (for analytics)
    all_transactions = list(
        transactions_collection.find(
            {"card_id": {"$in": card_ids}},
            {"_id": 0}
        )
    )

    # Latest 10 transactions (for UI)
    recent_transactions = list(
        transactions_collection.find(
            {"card_id": {"$in": card_ids}},
            {"_id": 0}
        )
        .sort("date", -1)
        .limit(10)
    )

    return {
        "customer": customer,

        "analytics": {

            "total_spending": total_spending(all_transactions),

            "average_transaction": average_transaction(all_transactions),

            "total_cards": len(cards),

            "total_transactions": len(all_transactions),

            "recent_transaction_count": len(recent_transactions),

            "online_transactions": online_transaction_count(all_transactions),

            "chip_transactions": chip_transaction_count(all_transactions),

            "swipe_transactions": swipe_transaction_count(all_transactions),

            "top_merchant": top_merchant(all_transactions),

            "top_mcc": top_mcc(all_transactions),

            "total_credit_limit": total_credit_limit(cards)
        },

        "cards": cards,

        "recent_transactions": recent_transactions
    }


@router.get("/customer/{customer_id}/summary")
def customer_summary(customer_id: int):

    summary = get_customer_summary(customer_id)

    if summary is None:
        return {"message": "Customer not found"}

    return summary