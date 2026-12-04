
def calculate_order_total(price, quantity, tax_rate=0.0):
    """
    Calculate the total price of an order.

    Args:
        price: Price of one item.
        quantity: Number of items.
        tax_rate: Tax rate expressed as a decimal.

    Returns:
        Total order amount.
    """

    if price < 0:
        raise ValueError("Price cannot be negative")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if not 0 <= tax_rate <= 1:
        raise ValueError("Tax rate must be between 0 and 1")

    subtotal = price * quantity
    tax = subtotal * tax_rate

    return round(subtotal + tax, 2)


def get_application_status():
    return {
        "application": "DevOpsFlow AI",
        "status": "healthy",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    total = calculate_order_total(100, 2, 0.18)

    print("DevOpsFlow AI")
    print("Application Status:", get_application_status())
    print("Order Total:", total)
