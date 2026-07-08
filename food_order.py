def calculate_total(price, quantity):
    """Calculate total payment for food order with input validation."""
    if not isinstance(price, (int, float)) or price <= 0:
        raise ValueError("invalid price")
    if not isinstance(quantity, int) or quantity <= 0:
        raise ValueError("invalid quantity")
    return price * quantity