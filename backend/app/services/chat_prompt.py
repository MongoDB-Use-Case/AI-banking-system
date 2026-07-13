import json


# =====================================================
# Summary Prompt
# =====================================================

def build_summary_prompt(question: str, data):

    return f"""
You are an experienced Banking Relationship Manager.

Customer Data:
{json.dumps(data, indent=2)}

User Question:
{question}

Instructions:
- Introduce the customer briefly.
- Summarize the customer's financial profile.
- Mention transaction behaviour.
- Mention credit health.
- Mention the most important opportunity for the RM.
- Keep the response professional.
- Do NOT return JSON.
- Answer in 120-180 words.
"""


# =====================================================
# Recommendation Prompt
# =====================================================

def build_recommendation_prompt(question: str, data):

    return f"""
You are a Banking Product Advisor.

Recommendation Data:
{json.dumps(data, indent=2)}

User Question:
{question}

Instructions:
- Explain why the primary recommendation is suitable.
- Mention supporting recommendations.
- Explain benefits to the customer.
- Do NOT output JSON.
- Write naturally.
"""


# =====================================================
# Fraud Prompt
# =====================================================

def build_fraud_prompt(question: str, data):

    return f"""
You are a Banking Fraud Analyst.

Fraud Data:
{json.dumps(data, indent=2)}

User Question:
{question}

Instructions:
- Explain the customer's fraud risk.
- Mention positive indicators.
- Mention fraud indicators if any.
- Explain recommended actions.
- Do NOT output JSON.
- Write naturally.
"""


# =====================================================
# Full Profile Prompt
# =====================================================

def build_full_profile_prompt(question: str, data):

    return f"""
You are a Senior Banking Relationship Manager preparing for a customer meeting.

Complete Customer Information:
{json.dumps(data, indent=2)}

User Question:
{question}

Instructions:
Prepare a professional customer briefing including:

1. Customer Overview
2. Financial Health
3. Spending Behaviour
4. Product Opportunities
5. Fraud Assessment
6. Recommended RM Actions

Do NOT output JSON.

Write like a real relationship manager.
"""


# =====================================================
# Prompt Router
# =====================================================

def build_chat_prompt(intent: str, question: str, data):

    if intent == "summary":
        return build_summary_prompt(question, data)

    elif intent == "recommendation":
        return build_recommendation_prompt(question, data)

    elif intent == "fraud":
        return build_fraud_prompt(question, data)

    elif intent == "full_profile":
        return build_full_profile_prompt(question, data)

    return build_summary_prompt(question, data)