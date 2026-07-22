from bot.client import get_client


def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()
    if order_type == "MARKET":
        response = client.place_order(
            category="linear",
            symbol=symbol,
            side=side,
            orderType=order_type,
            qty=quantity,
        )
    else:
        response = client.place_order(
            category="linear",
            symbol=symbol,
            side=side,
            orderType=order_type,
            qty=quantity,
            price=price,
            timeInForce="GTC",
        )
    return response
