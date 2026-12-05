"""Cart pricing helpers."""

DISCOUNT_CODES = {"SAVE10": 10, "SAVE25": 25}


def subtotal(items):
    """Sum of price * qty for (price, qty) tuples."""
    return sum(price * qty for price, qty in items)


def apply_discount(total, code):
    """Return total after applying a percentage discount code.

    Unknown codes leave the total unchanged.
    """
    pct = DISCOUNT_CODES.get(code)
    if pct is None:
        return total
    return total - total * pct
