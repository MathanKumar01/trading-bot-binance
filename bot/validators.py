from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP"}


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None,
) -> None:
    if not symbol or not symbol.strip():
        raise ValueError("Symbol is required")

    normalized_side = side.upper()
    normalized_type = order_type.upper()

    if normalized_side not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Use BUY or SELL.")

    if normalized_type not in VALID_ORDER_TYPES:
        raise ValueError("Invalid order type. Use MARKET, LIMIT, or STOP.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    if normalized_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT order")
        if price <= 0:
            raise ValueError("Price must be greater than 0")

    if normalized_type == "STOP":
        if stop_price is None:
            raise ValueError("Stop price is required for STOP order")
        if stop_price <= 0:
            raise ValueError("Stop price must be greater than 0")
