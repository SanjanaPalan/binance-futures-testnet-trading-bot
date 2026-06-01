import argparse
import logging

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import *

from bot.logging_config import (
    setup_logger
)

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument(
    "--symbol",
    required=True
)

parser.add_argument(
    "--side",
    required=True
)

parser.add_argument(
    "--type",
    required=True
)

parser.add_argument(
    "--quantity",
    required=True,
    type=float
)

parser.add_argument(
    "--price",
    type=float
)

args = parser.parse_args()

try:

    validate_side(args.side)

    validate_order_type(args.type)

    validate_quantity(args.quantity)

    client = BinanceClient().client
    print("Connected to Binance")

    manager = OrderManager(client)

    print("\nOrder Request")
    print("--------------------")

    print(f"Symbol : {args.symbol}")
    print(f"Side   : {args.side}")
    print(f"Type   : {args.type}")
    print(f"Qty    : {args.quantity}")

    if args.type == "MARKET":

        response = manager.place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )

    else:

        if args.price is None:

            raise ValueError(
                "Price is required for LIMIT order"
            )

        response = manager.place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\nOrder Response")
    print("--------------------")

    print(
        f"Order ID : "
        f"{response.get('orderId')}"
    )

    print(
        f"Status : "
        f"{response.get('status')}"
    )

    print(
        f"Executed Qty : "
        f"{response.get('executedQty')}"
    )

    print("\nSUCCESS")

    logging.info(response)

except Exception as e:

    logging.error(str(e))

    print("\nFAILED")
    print(e)