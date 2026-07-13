import json


def build_copilot_prompt(customer, analytics):
    prompt = f"""
You are a Senior Banking Relationship Manager.

Analyze the customer information below and provide actionable banking insights.

Customer Profile:
{json.dumps(customer, indent=2)}

Analytics:
{json.dumps(analytics, indent=2)}

Return ONLY valid JSON in the following format.

{{
  "customer_profile": {{
    "segment": "",
    "income_level": "",
    "credit_health": ""
  }},
  "financial_health": {{
    "summary": "",
    "risk_level": ""
  }},
  "recommended_products": [
    ""
  ],
  "rm_actions": [
    ""
  ],
  "executive_summary": ""
}}

Do not include markdown.
Do not explain.
Return JSON only.
"""

    return prompt