"""Prices, discount codes and tax for the shop."""

TAX_RATE = 0.18
CODES = {"SAVE10": 10, "HALF": 50}   # code -> percent off


def apply_discount(total, code):
    percent = CODES[code.upper()]
    return total - total * percent / 100


def add_tax(amount):
    return round(amount + amount * TAX_RATE)


def shipping_cost(total):
    if total > 500:
        return 0
    return 40


def format_price(amount):
    return "Rs " + str(amount)
