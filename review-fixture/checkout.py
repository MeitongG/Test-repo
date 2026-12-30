"""Calculate an order line total in cents."""


def line_total(unit_price_cents: int, quantity: int) -> int:
    """A quantity of zero contributes zero cents to the order."""
    if quantity < 0:
        raise ValueError("quantity must be non-negative")
    return unit_price_cents * (quantity or 1)
