"""CLI entry point for placing Binance Futures Testnet orders."""

from __future__ import annotations

import argparse
import logging
import os
import sys

from bot.client import BinanceAPIError, BinanceFuturesClient, BinanceNetworkError
from bot.logging_config import setup_logging
from bot.orders import OrderRequest, OrderService, summarize_response
from bot.validators import (
    ValidationError,
    normalize_symbol,
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Place Binance Futures Testnet orders.")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", dest="order_type", required=True, help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT)")
    parser.add_argument(
        "--log-file",
        default="logs/trading_bot.log",
        help="Log file path (default: logs/trading_bot.log)",
    )
    return parser


def print_order_request(order: OrderRequest) -> None:
    print("Order Request")
    print(f"- symbol: {order.symbol}")
    print(f"- side: {order.side}")
    print(f"- type: {order.order_type}")
    print(f"- quantity: {order.quantity}")
    print(f"- price: {order.price if order.price is not None else 'N/A'}")


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    setup_logging(args.log_file)
    logger = logging.getLogger("cli")

    try:
        symbol = normalize_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
    except ValidationError as exc:
        logger.error("Validation error: %s", exc)
        print(f"❌ Validation error: {exc}")
        return 2

    order = OrderRequest(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
    )
    print_order_request(order)

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    if not api_key or not api_secret:
        message = "BINANCE_API_KEY and BINANCE_API_SECRET must be set as environment variables."
        logger.error(message)
        print(f"❌ {message}")
        return 2

    client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
    service = OrderService(client)

    try:
        response = service.place_order(order)
    except BinanceAPIError as exc:
        print(f"❌ API error: {exc}")
        return 1
    except BinanceNetworkError as exc:
        print(f"❌ Network error: {exc}")
        return 1

    print(summarize_response(response))
    print("✅ Order placed successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
