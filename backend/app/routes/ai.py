from fastapi import APIRouter

from app.routes.summary import get_customer_summary
from app.services.prompt_service import build_customer_summary_prompt
from app.services.ollama_service import ask_ollama
from app.services.recommendation_service import recommend_product

router = APIRouter()


@router.get("/customer/{customer_id}/ai-summary")
def ai_customer_summary(customer_id: int):

    # Get Customer 360 Data
    summary = get_customer_summary(customer_id)

    if summary is None:
        return {
            "message": "Customer not found"
        }

    # Get Recommendation
    recommendation = recommend_product(summary)

    # Build AI Prompt
    prompt = build_customer_summary_prompt(summary)

    # Ask Ollama
    ai_response = ask_ollama(prompt)

    return {

        "customer_id": customer_id,

        "customer": summary["customer"],

        "analytics": summary["analytics"],

        "recommended_product": recommendation,

        "ai_summary": ai_response

    }