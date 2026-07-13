import re
from collections import Counter


def amount_to_float(amount):

    if amount is None:
        return 0

    return float(
        re.sub(r"[$,]", "", amount)
    )


def total_spending(transactions):

    return round(
        sum(
            amount_to_float(tx["amount"])
            for tx in transactions
        ),
        2
    )


def average_transaction(transactions):

    if not transactions:
        return 0

    return round(
        total_spending(transactions) / len(transactions),
        2
    )


def online_transaction_count(transactions):

    return sum(
        1
        for tx in transactions
        if tx["use_chip"] == "Online Transaction"
    )


def chip_transaction_count(transactions):

    return sum(
        1
        for tx in transactions
        if tx["use_chip"] == "Chip Transaction"
    )


def swipe_transaction_count(transactions):

    return sum(
        1
        for tx in transactions
        if tx["use_chip"] == "Swipe Transaction"
    )


def top_merchant(transactions):

    if not transactions:
        return None

    merchants = [
        tx["merchant_id"]
        for tx in transactions
    ]

    return Counter(merchants).most_common(1)[0][0]


def top_mcc(transactions):

    if not transactions:
        return None

    categories = [
        tx["mcc"]
        for tx in transactions
    ]

    return Counter(categories).most_common(1)[0][0]


def total_credit_limit(cards):

    total = 0

    for card in cards:

        value = re.sub(
            r"[$,]",
            "",
            card["credit_limit"]
        )

        total += float(value)

    return round(total, 2)