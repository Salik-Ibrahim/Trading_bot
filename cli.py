import argparse
from bot.validators import (
    validate_symbol,
    validate_quantity,
    validate_price,
)
from bot.orders import place_order
from bot.logging_configuration import get_logger


def main():
    parser = argparse.ArgumentParser()
    # python cli.py --symbol <SYMBOL> --side <BUY/SELL> --order-type <MARKET/LIMIT> --quantity <QTY> [--price <PRICE>] , format for command in bash
    logger = get_logger()
    parser.add_argument(
        "--symbol",
        type=str,
        required=True,
        help="Trading symbol (e.g., BTCUSDT)"
    )
    parser.add_argument(
        "--side",
        type=str,
        choices=["BUY", "SELL"],
        required=True,
        help="BUY or SELL"
    )
    parser.add_argument(
        "--order-type",
        type=str,
        choices=["MARKET", "LIMIT"],
        required=True,
        help="MARKET or LIMIT"
    )
    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Amount of asset to trade"
    )
    parser.add_argument(
        "--price",
        type=float,
        required=False,
        help="Limit price for a LIMIT order"
    )

    args = parser.parse_args()

    try:
        validate_symbol(args.symbol)
        validate_quantity(args.quantity)
        validate_price(args.price, args.order_type)
        response = place_order(args.symbol, args.side,
                               args.order_type, args.quantity, args.price)
        logger.info(f"Order placed successfully: {response}")
        print(response)
    except ValueError as e:
        logger.error(f"Validation error : {e}")
        print(f"Validation Error: {e}")
    except Exception as e:
        logger.error(f"Unexpected error : {e}")
        print(f"Unexpected error : {e}")


if __name__ == "__main__":
    main()
