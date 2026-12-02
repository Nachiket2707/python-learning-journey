"""Inventory report using a package-relative import."""


from .calculations import calculate_total


def generate_report(prices, quantities):
    total = calculate_total(prices, quantities)
    return f"===== INVENTORY REPORT =====\nTotal Inventory Value: INR {total}"
