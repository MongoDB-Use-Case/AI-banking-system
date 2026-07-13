from app.services.mcc import get_mcc_name


def recommend_product(summary):

    customer = summary["customer"]
    analytics = summary["analytics"]

    credit_score = customer["credit_score"]
    income = int(customer["yearly_income"].replace("$", "").replace(",", ""))

    category = get_mcc_name(
        analytics["top_mcc"]
    )

    # Premium Customer
    if credit_score >= 740 and income >= 50000:
        return {
            "product": "Premium Rewards Credit Card",
            "reason": "Excellent credit profile with good income."
        }

    # Travel
    if category == "Travel Services":
        return {
            "product": "Travel Rewards Card",
            "reason": "Customer spends frequently on travel-related services."
        }

    # Grocery
    if category == "Grocery Stores":
        return {
            "product": "Cashback Grocery Card",
            "reason": "Customer spends frequently at grocery stores."
        }

    # Fuel
    if category == "Fuel Stations":
        return {
            "product": "Fuel Cashback Card",
            "reason": "Customer regularly spends on fuel."
        }

    # Digital
    if analytics["online_transactions"] > analytics["chip_transactions"]:
        return {
            "product": "Digital Banking Package",
            "reason": "Customer prefers online transactions."
        }

    return {
        "product": "Standard Cashback Card",
        "reason": "General spending profile."
    }