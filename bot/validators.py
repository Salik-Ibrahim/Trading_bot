def validate_symbol(symbol):
    if not symbol or symbol.strip() == "":
        raise ValueError("Symbol cannot be empty")


def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity should be greater than 0")


def validate_price(price, order_type):
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for Limit orders")
        if price <= 0:
            raise ValueError("Price should be greater than 0")
