def shipping_label(order, customers):
    """Build the label. Guests have no entry in customers."""
    customer = customers.get(order["customer_id"])
    return customer["name"].title() + ", " + order["address"]
