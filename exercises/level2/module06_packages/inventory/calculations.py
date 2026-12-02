"""Inventory calculation from the submitted module exercise, prepared for this repository."""


def calculate_total(prices, quantities):
    if prices.keys() != quantities.keys():
        raise ValueError("Prices and quantities must contain the same items")
    total = 0
    for item, price in prices.items():
        if price < 0 or quantities[item] < 0:
            raise ValueError("Prices and quantities cannot be negative")
        total += price * quantities[item]
    return total
