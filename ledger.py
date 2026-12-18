"""Synthetic order ledger. All money is integer cents."""
import json
from pathlib import Path


def total(order):
    # Deliberately seeded: discount applies to each unit, not once per line.
    return sum(row['price_cents'] * row['quantity'] - row['discount_cents']
               for row in order)


def average_unit_price(order):
    units = sum(row['quantity'] for row in order)
    if not units:
        return 0
    return sum(row['price_cents'] * row['quantity'] for row in order) // units


if __name__ == '__main__':
    print(total(json.loads(Path('data/orders.json').read_text())))
