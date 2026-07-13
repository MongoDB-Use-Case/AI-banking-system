from app.services.mcc import get_mcc_name
from app.services.merchant_lookup import get_merchant_name
from app.services.recommendation_service import recommend_product


def build_customer_summary_prompt(summary):

    customer = summary["customer"]
    analytics = summary["analytics"]

    # Convert IDs into business-friendly names
    category = get_mcc_name(
        analytics["top_mcc"]
    )

    merchant = get_merchant_name(
        analytics["top_merchant"]
    )

    recommendation = recommend_product(summary)

    prompt = f"""
You are a Senior Relationship Manager working for a leading bank.

Your job is to analyze the customer profile and generate an executive-quality banking summary.

IMPORTANT RULES:

- Use ONLY the information provided below.
- Do NOT invent facts or assumptions.
- If information is unavailable, explicitly state that it is unavailable.
- Write in a professional banking tone.
- Focus on actionable business insights.

--------------------------------------------------
CUSTOMER PROFILE
--------------------------------------------------

Age: {customer["current_age"]}

Gender: {customer["gender"]}

Annual Income: {customer["yearly_income"]}

Credit Score: {customer["credit_score"]}

Number of Cards: {analytics["total_cards"]}

Total Credit Limit: ${analytics["total_credit_limit"]}

--------------------------------------------------
BANKING ANALYTICS
--------------------------------------------------

Total Transactions: {analytics["total_transactions"]}

Total Spending: ${analytics["total_spending"]}

Average Transaction: ${analytics["average_transaction"]}

Online Transactions: {analytics["online_transactions"]}

Chip Transactions: {analytics["chip_transactions"]}

Swipe Transactions: {analytics["swipe_transactions"]}

Top Merchant: {merchant}

Top Spending Category: {category}

--------------------------------------------------
SYSTEM RECOMMENDATION
--------------------------------------------------

Recommended Product:
{recommendation["product"]}

Reason:
{recommendation["reason"]}

--------------------------------------------------
INSTRUCTIONS
--------------------------------------------------

Generate the response using the following headings:

1. Customer Overview

2. Spending Behaviour

3. Financial Health

4. Risk Assessment

5. Product Recommendation

6. Relationship Manager Next Best Action

Keep the response under 250 words.

Do not repeat raw numbers unnecessarily.
Explain what the numbers mean from a banking perspective.
"""

    return prompt