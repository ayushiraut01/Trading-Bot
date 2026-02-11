"""CLI input validators."""

from __future__ import annotations


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


class ValidationError(ValueError):
    """Raised when CLI input validation fails."""


def normalize_symbol(symbol: str) -> str:
    value = symbol.strip().upper()
    if not value:
        raise ValidationError("Symbol is required.")
    if not value.endswith("USDT"):
        raise ValidationError("Only USDT-M symbols are supported (e.g., BTCUSDT).")
    return value


def validate_side(side: str) -> str:
    value = side.strip().upper()
    if value not in VALID_SIDES:
        raise ValidationError(f"Invalid side '{side}'. Allowed values: BUY, SELL.")
    return value


def validate_order_type(order_type: str) -> str:
    value = order_type.strip().upper()
    if value not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Invalid order type '{order_type}'. Allowed values: MARKET, LIMIT."
        )
    return value


def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValidationError("Quantity must be a positive number.")
    return quantity


def validate_price(price: float | None, order_type: str) -> float | None:
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValidationError("Price must be a positive number.")
        return price
    return None
