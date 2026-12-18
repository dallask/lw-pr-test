"""A tiny shopping cart. Invented content for a Linewright test repo."""


def cart_total(lines):
    """Return the sum of price * qty over lines, rounded to cents."""
    return round(sum(line["price"] * line["qty"] for line in lines), 2)
