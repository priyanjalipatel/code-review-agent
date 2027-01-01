def shipping_label(order, customers):
    """Build the label. Guests have no entry in customers."""
    customer = customers.get(order["customer_id"])
    if customer is None:
        return order["address"]
    return customer["name"].title() + ", " + order["address"]
