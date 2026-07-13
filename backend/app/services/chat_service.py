import re
import json

from app.services.copilot_service import get_customer_profile
from app.services.recommendation_engine import recommend_products
from app.services.fraud_service import fraud_insights

from app.services.chat_prompt import build_chat_prompt
from app.services.ollama_service import ask_ollama_text


# =====================================================
# Detect User Intent
# =====================================================

def detect_intent(question: str):

    question = question.lower()

    # Customer Summary
    if any(word in question for word in [
        "summary",
        "summarize",
        "overview",
        "who is",
        "customer",
        "financial health",
        "meeting",
        "discuss",
        "tell me about"
    ]):
        return "summary"

    # Product Recommendation
    if any(word in question for word in [
        "recommend",
        "recommendation",
        "product",
        "offer",
        "cross sell",
        "upsell",
        "investment",
        "loan"
    ]):
        return "recommendation"

    # Fraud
    if any(word in question for word in [
        "fraud",
        "risk",
        "suspicious",
        "safe",
        "security",
        "scam"
    ]):
        return "fraud"

    # Full Profile
    if any(word in question for word in [
        "complete",
        "full",
        "everything",
        "360",
        "profile"
    ]):
        return "full_profile"

    return "unknown"


# =====================================================
# Extract Customer ID
# =====================================================

def extract_customer_id(question: str):

    match = re.search(r"\d+", question)

    if match:
        return int(match.group())

    return None


# =====================================================
# AI Banking Chat
# =====================================================

def process_chat(question: str):

    intent = detect_intent(question)

    customer_id = extract_customer_id(question)

    if customer_id is None:

        return {
            "success": False,
            "message": "Please provide a valid customer ID."
        }

    # =================================================
    # Summary
    # =================================================

    if intent == "summary":

        data = {

            "copilot": get_customer_profile(customer_id),

            "recommendation": recommend_products(customer_id),

            "fraud": fraud_insights(customer_id)

        }

    # =================================================
    # Recommendation
    # =================================================

    elif intent == "recommendation":

        data = recommend_products(customer_id)

    # =================================================
    # Fraud
    # =================================================

    elif intent == "fraud":

        data = fraud_insights(customer_id)

    # =================================================
    # Full Profile
    # =================================================

    elif intent == "full_profile":

        data = {

            "copilot": get_customer_profile(customer_id),

            "recommendation": recommend_products(customer_id),

            "fraud": fraud_insights(customer_id)

        }

    else:

        return {
            "success": False,
            "message": (
                "I couldn't understand your request.\n"
                "Try asking:\n"
                "- Who is customer 819?\n"
                "- Recommend products for customer 819\n"
                "- Is customer 819 risky?\n"
                "- Give complete profile of customer 819"
            )
        }

    # =================================================
    # Validate Customer
    # =================================================

    if data is None:

        return {
            "success": False,
            "message": "Customer not found."
        }

    # =================================================
    # Prompt
    # =================================================

    prompt = build_chat_prompt(
        intent,
        question,
        data
    )

    # =================================================
    # AI Response
    # =================================================

    ai_response = ask_ollama_text(prompt)

    answer = ai_response

    try:

        parsed = json.loads(ai_response)

        if isinstance(parsed, dict):

            answer = parsed.get(
                "response",
                ai_response
            )

    except Exception:
        pass

    # =================================================
    # Final Response
    # =================================================

    return {

        "success": True,

        "intent": intent,

        "customer_id": customer_id,

        "question": question,

        "answer": answer,

        "data": data

    }