from app.database import (
    users_collection,
    cards_collection,
    transactions_collection
)

from app.services.copilot_analytics import generate_analytics


def fraud_insights(customer_id: int):

    # ==========================================
    # Customer
    # ==========================================

    customer = users_collection.find_one(
        {"id": customer_id},
        {"_id": 0}
    )

    if not customer:
        return None

    # ==========================================
    # Cards
    # ==========================================

    cards = list(
        cards_collection.find(
            {"client_id": customer_id},
            {"_id": 0}
        )
    )

    # ==========================================
    # Transactions
    # ==========================================

    card_ids = [card["id"] for card in cards]

    transactions = []

    if card_ids:
        transactions = list(
            transactions_collection.find(
                {
                    "card_id": {
                        "$in": card_ids
                    }
                },
                {"_id": 0}
            )
        )

    # ==========================================
    # Analytics
    # ==========================================

    analytics = generate_analytics(
        customer,
        cards,
        transactions
    )

    # ==========================================
    # Initialize
    # ==========================================

    risk_score = 0

    fraud_indicators = []

    positive_indicators = []

    alerts = []

    recommended_actions = []

    # ==========================================
    # Dark Web Cards
    # ==========================================

    dark_cards = sum(
        1
        for card in cards
        if card["card_on_dark_web"].lower() == "yes"
    )

    if dark_cards > 0:

        risk_score += 40

        fraud_indicators.append({
            "indicator": "Dark Web Exposure",
            "severity": "High",
            "points": 40,
            "description": f"{dark_cards} card(s) detected on the dark web."
        })

        alerts.append(
            "Replace compromised card immediately."
        )

    else:

        positive_indicators.append(
            "No cards exposed on the dark web."
        )

    # ==========================================
    # Credit Score
    # ==========================================

    credit_score = customer["credit_score"]

    if credit_score < 600:

        risk_score += 15

        fraud_indicators.append({
            "indicator": "Low Credit Score",
            "severity": "Medium",
            "points": 15,
            "description": "Low credit score may indicate elevated financial risk."
        })

    elif credit_score >= 750:

        positive_indicators.append(
            "Excellent credit score."
        )

    # ==========================================
    # Online Transactions
    # ==========================================

    online_transactions = analytics["chip_usage"].get(
        "Online Transaction",
        0
    )

    online_percentage = (
        (online_transactions / analytics["total_transactions"]) * 100
        if analytics["total_transactions"] > 0
        else 0
    )

    if online_percentage > 40:

        risk_score += 10

        fraud_indicators.append({
            "indicator": "High Online Activity",
            "severity": "Low",
            "points": 10,
            "description": "High percentage of online transactions."
        })

    else:

        positive_indicators.append(
            "Normal online transaction activity."
        )

    # ==========================================
    # Fraud Related Errors
    # ==========================================

    fraud_keywords = [
        "Bad CVV",
        "Bad Card Number",
        "Bad Zipcode"
    ]

    fraud_errors = 0

    for tx in transactions:

        err = tx.get("errors", "")

        if any(keyword in err for keyword in fraud_keywords):
            fraud_errors += 1

    fraud_error_rate = (
        fraud_errors / analytics["total_transactions"]
        if analytics["total_transactions"] > 0
        else 0
    )

    if fraud_error_rate > 0.03:

        risk_score += 20

        fraud_indicators.append({
            "indicator": "Fraud Related Transaction Errors",
            "severity": "Medium",
            "points": 20,
            "description": f"{fraud_errors} fraud-related transaction errors detected."
        })

        alerts.append(
            "Review declined transactions."
        )

    else:

        positive_indicators.append(
            "No significant fraud-related transaction errors."
        )

    # ==========================================
    # Transaction Volume
    # ==========================================

    if analytics["total_transactions"] > 5000:

        risk_score += 10

        fraud_indicators.append({
            "indicator": "Very High Transaction Volume",
            "severity": "Low",
            "points": 10,
            "description": "Customer has unusually high transaction activity."
        })

    # ==========================================
    # Multiple Cards
    # ==========================================

    if analytics["cards_owned"] > 5:

        risk_score += 5

        fraud_indicators.append({
            "indicator": "Multiple Active Cards",
            "severity": "Low",
            "points": 5,
            "description": "Customer owns many active cards."
        })

    # ==========================================
    # Spending Behaviour
    # ==========================================

    if analytics["total_spent"] > 250000:

        positive_indicators.append(
            "High spending appears consistent with customer activity."
        )

    # ==========================================
    # Risk Assessment
    # ==========================================

    if risk_score >= 60:

        risk_level = "High"

        overall_status = "High Risk"

        recommended_actions.append(
            "Immediate fraud investigation required."
        )

    elif risk_score >= 30:

        risk_level = "Medium"

        overall_status = "Monitor"

        recommended_actions.append(
            "Increase fraud monitoring."
        )

    else:

        risk_level = "Low"

        overall_status = "Healthy"

        recommended_actions.append(
            "Continue routine monitoring."
        )

    # ==========================================
    # Fraud Summary
    # ==========================================

    if risk_level == "Low":

        fraud_summary = (
            "Customer exhibits a healthy transaction profile with "
            "no significant fraud indicators detected."
        )

    elif risk_level == "Medium":

        fraud_summary = (
            "Customer shows moderate fraud risk. "
            "Additional monitoring is recommended."
        )

    else:

        fraud_summary = (
            "Customer presents a high fraud risk. "
            "Immediate investigation is recommended."
        )

    # ==========================================
    # Response
    # ==========================================

    return {

        "customer_id": customer_id,

        "risk_assessment": {

            "risk_score": risk_score,

            "risk_level": risk_level,

            "overall_status": overall_status

        },

        "fraud_summary": fraud_summary,

        "positive_indicators": positive_indicators,

        "fraud_indicators": fraud_indicators,

        "alerts": alerts,

        "recommended_actions": recommended_actions,

        "analytics_used": {

            "total_transactions": analytics["total_transactions"],

            "total_spent": analytics["total_spent"],

            "cards_owned": analytics["cards_owned"],

            "online_percentage": round(
                online_percentage,
                2
            ),

            "credit_score": credit_score

        }

    }