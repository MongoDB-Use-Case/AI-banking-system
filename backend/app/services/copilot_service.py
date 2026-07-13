import json

from app.database import (
    users_collection,
    cards_collection,
    transactions_collection
)

from app.services.copilot_analytics import generate_analytics
from app.services.copilot_prompt import build_copilot_prompt
from app.services.ollama_service import ask_ollama


def get_customer_profile(customer_id: int):
    # ---------------------------------
    # Get Customer
    # ---------------------------------
    customer = users_collection.find_one(
        {"id": customer_id},
        {"_id": 0}
    )

    if not customer:
        return None

    # ---------------------------------
    # Get Customer Cards
    # ---------------------------------
    cards = list(
        cards_collection.find(
            {"client_id": customer_id},
            {"_id": 0}
        )
    )

    # ---------------------------------
    # Get Customer Transactions
    # ---------------------------------
    card_ids = [card["id"] for card in cards]

    transactions = []

    if card_ids:
        transactions = list(
            transactions_collection.find(
                {"card_id": {"$in": card_ids}},
                {"_id": 0}
            )
        )

    # ---------------------------------
    # Generate Analytics
    # ---------------------------------
    analytics = generate_analytics(
        customer,
        cards,
        transactions
    )

    # ---------------------------------
    # Build AI Prompt
    # ---------------------------------
    prompt = build_copilot_prompt(
        customer,
        analytics
    )

    # ---------------------------------
    # Ask Ollama
    # ---------------------------------
    ai_response = ask_ollama(prompt)

    # ---------------------------------
    # Parse AI Response
    # ---------------------------------
    if isinstance(ai_response, dict):
        # ollama_service already returned an error dictionary
        copilot_response = ai_response

    else:
        try:
            copilot_response = json.loads(ai_response)

        except json.JSONDecodeError:
            copilot_response = {
                "error": "Ollama returned invalid JSON.",
                "raw_response": ai_response
            }

    # ---------------------------------
    # Final API Response
    # ---------------------------------
    return {
        "customer": customer,
        "analytics": analytics,
        "copilot": copilot_response
    }