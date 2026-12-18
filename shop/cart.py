"""A tiny shopping cart. Invented content for a Linewright test repo."""


def cart_total(lines):
    """Return the sum of price * qty over lines, rounded to cents."""
    return round(sum(line["price"] * line["qty"] for line in lines), 2)


CODES = {"SAVE10": 0.10}


def apply_code(total, code):
    """Apply a discount code to a cart total."""
    if code not in CODES:
        raise ValueError(f"unknown discount code: {code}")
    return round(total * (1 - CODES[code]), 2)
