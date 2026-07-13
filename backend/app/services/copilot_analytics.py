from collections import Counter


def parse_amount(amount):
    """
    Convert "$123.45" or "$-45.00" into float.
    """
    try:
        return float(amount.replace("$", "").replace(",", ""))
    except:
        return 0.0


def generate_analytics(customer, cards, transactions):

    amounts = [parse_amount(t["amount"]) for t in transactions]

    total_transactions = len(transactions)

    total_spent = sum(abs(x) for x in amounts)

    avg_transaction = (
        total_spent / total_transactions
        if total_transactions
        else 0
    )

    chip_usage = Counter(
        t["use_chip"] for t in transactions
    )

    merchant_states = Counter(
        t["merchant_state"]
        for t in transactions
        if t["merchant_state"]
    )

    return {
        "total_transactions": total_transactions,

        "total_spent": round(total_spent, 2),

        "average_transaction": round(avg_transaction, 2),

        "cards_owned": len(cards),

        "credit_score": customer["credit_score"],

        "chip_usage": dict(chip_usage),

        "top_states": merchant_states.most_common(5)
    }