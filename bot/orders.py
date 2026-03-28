import logging
from typing import Optional

from .client import BinanceClient
from .validators import validate_order_inputs


class OrderService:
    def __init__(self, client: Optional[BinanceClient] = None) -> None:
        self.client = client or BinanceClient()

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        stop_price: Optional[float] = None,
    ):
        side = side.upper()
        order_type = order_type.upper()

        validate_order_inputs(symbol, side, order_type, quantity, price, stop_price)

        order_params = {
            "symbol": symbol.upper(),
            "side": side,
            "quantity": quantity,
        }

        if order_type == "MARKET":
            order_params["type"] = "MARKET"
        elif order_type == "LIMIT":
            order_params["type"] = "LIMIT"
            order_params["price"] = price
            order_params["timeInForce"] = "GTC"
        elif order_type == "STOP":
            order_params["type"] = "STOP_MARKET"
            order_params["stopPrice"] = stop_price
        else:
            raise ValueError("Unsupported order type")

        response = self.client.new_order(**order_params)
        logging.info("Order placed successfully. orderId=%s status=%s", response.get("orderId"), response.get("status"))
        return response
