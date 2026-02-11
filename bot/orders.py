"""Order placement service layer."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any

from bot.client import BinanceAPIError, BinanceFuturesClient, BinanceNetworkError


@dataclass
class OrderRequest:
    symbol: str
    side: str
    order_type: str
    quantity: float
    price: float | None = None


class OrderService:
    """Coordinates order creation and response formatting."""

    def __init__(self, client: BinanceFuturesClient) -> None:
        self.client = client
        self.logger = logging.getLogger(self.__class__.__name__)

    def place_order(self, order: OrderRequest) -> dict[str, Any]:
        self.logger.info("Placing order request=%s", order)
        try:
            response = self.client.create_order(
                symbol=order.symbol,
                side=order.side,
                order_type=order.order_type,
                quantity=order.quantity,
                price=order.price,
            )
            self.logger.info("Order placed successfully orderId=%s", response.get("orderId"))
            return response
        except (BinanceAPIError, BinanceNetworkError):
            self.logger.exception("Failed to place order")
            raise


def summarize_response(response: dict[str, Any]) -> str:
    """Build a readable order response summary."""
    return (
        "Order Response\n"
        f"- orderId: {response.get('orderId')}\n"
        f"- status: {response.get('status')}\n"
        f"- executedQty: {response.get('executedQty')}\n"
        f"- avgPrice: {response.get('avgPrice', 'N/A')}"
    )
