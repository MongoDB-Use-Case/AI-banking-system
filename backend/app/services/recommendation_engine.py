from app.database import (
    users_collection,
    cards_collection,
    transactions_collection
)

from app.services.copilot_analytics import generate_analytics


def parse_money(value: str) -> float:
    return float(value.replace("$", "").replace(",", ""))


def recommend_products(customer_id: int):

    # -------------------------------------
    # Customer
    # -------------------------------------
    customer = users_collection.find_one(
        {"id": customer_id},
        {"_id": 0}
    )

    if not customer:
        return None

    # -------------------------------------
    # Cards
    # -------------------------------------
    cards = list(
        cards_collection.find(
            {"client_id": customer_id},
            {"_id": 0}
        )
    )

    # -------------------------------------
    # Transactions
    # -------------------------------------
    card_ids = [card["id"] for card in cards]

    transactions = []

    if card_ids:
        transactions = list(
            transactions_collection.find(
                {"card_id": {"$in": card_ids}},
                {"_id": 0}
            )
        )

    # -------------------------------------
    # Analytics
    # -------------------------------------
    analytics = generate_analytics(
        customer,
        cards,
        transactions
    )

    age = customer["current_age"]
    credit_score = customer["credit_score"]
    yearly_income = parse_money(customer["yearly_income"])
    debt = parse_money(customer["total_debt"])

    online_tx = analytics["chip_usage"].get(
        "Online Transaction",
        0
    )

    recommendations = []

    # =====================================
    # Retirement Planning
    # =====================================
    if age >= 50:
        recommendations.append({
            "name": "Retirement Investment Plan",
            "score": 95,
            "reason": "Customer is nearing retirement age and may benefit from long-term retirement planning."
        })

    # =====================================
    # Premium Credit Card
    # =====================================
    if credit_score >= 720:
        recommendations.append({
            "name": "Premium Rewards Credit Card",
            "score": 90,
            "reason": "Excellent credit score qualifies for premium card benefits."
        })

    # =====================================
    # Wealth Management
    # =====================================
    if yearly_income >= 75000 and analytics["total_spent"] >= 100000:
        recommendations.append({
            "name": "Wealth Management Services",
            "score": 90,
            "reason": "Customer demonstrates strong income and significant spending."
        })

    # =====================================
    # Card Upgrade
    # =====================================
    if analytics["cards_owned"] >= 3:
        recommendations.append({
            "name": "Card Upgrade Program",
            "score": 87,
            "reason": "Multiple active cards make the customer eligible for premium card consolidation."
        })

    # =====================================
    # Digital Banking
    # =====================================
    online_percentage = (
        (online_tx / analytics["total_transactions"]) * 100
        if analytics["total_transactions"] > 0 else 0
    )

    if online_percentage >= 20:
        recommendations.append({
            "name": "Digital Banking Package",
            "score": 84,
            "reason": "Customer actively uses digital banking channels."
        })

    # =====================================
    # Personal Loan
    # =====================================
    debt_ratio = debt / yearly_income

    if debt_ratio < 0.60:
        recommendations.append({
            "name": "Personal Loan",
            "score": 80,
            "reason": "Healthy debt-to-income ratio indicates borrowing capacity."
        })

    # =====================================
    # Savings Account
    # =====================================
    recommendations.append({
        "name": "High Yield Savings Account",
        "score": 75,
        "reason": "Suitable for building emergency savings and earning higher interest."
    })

    # -------------------------------------
    # Sort Recommendations
    # -------------------------------------
    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    primary = recommendations[0]

    secondary = recommendations[1:4]

    return {
        "customer_id": customer_id,

        "analytics_used": {
            "total_transactions": analytics["total_transactions"],
            "total_spent": analytics["total_spent"],
            "cards_owned": analytics["cards_owned"],
            "online_transactions": online_tx,
            "online_percentage": round(online_percentage, 2),
            "credit_score": credit_score,
            "debt_to_income_ratio": round(debt_ratio, 2)
        },

        "primary_recommendation": primary,

        "other_recommendations": secondary
    }