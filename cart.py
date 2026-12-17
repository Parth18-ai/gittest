"""A simple shopping cart that uses pricing.py."""
from pricing import apply_discount, add_tax, shipping_cost, format_price


class Cart:
    def __init__(self, items=[]):
        self.items = items   # list of {"name": ..., "price": ..., "qty": ...}

    def add(self, name, price, qty=1):
        for item in self.items:
            if item["name"] == name:
                item["qty"] = qty
                return
        self.items.append({"name": name, "price": price, "qty": qty})

    def remove(self, name):
        for item in self.items:
            if item["name"] == name:
                self.items.remove(item)

    def subtotal(self):
        return sum(item["price"] for item in self.items)

    def checkout(self, code=None):
        total = self.subtotal()
        if code:
            total = apply_discount(total, code)
        total = add_tax(total) + shipping_cost(total)
        return format_price(total)
