def validate(order):
    if order.size <= 0:
        raise ValueError("Invalid order size")
    return True