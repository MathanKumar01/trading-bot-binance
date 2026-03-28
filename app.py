import logging
from typing import Any, Dict, Optional

from flask import Flask, render_template, request

from bot.logging_config import setup_logging
from bot.orders import OrderService


app = Flask(__name__)
setup_logging()


def _to_float(value: Optional[str], field_name: str) -> Optional[float]:
    if value is None or value.strip() == "":
        return None
    try:
        return float(value)
    except ValueError as exc:
        raise ValueError(f"{field_name} must be a number") from exc


@app.get("/")
def index():
    default_form = {
        "symbol": "BTCUSDT",
        "side": "BUY",
        "type": "MARKET",
        "qty": "0.002",
        "price": "",
    }
    return render_template("index.html", form=default_form, summary=None, response=None, error=None, success=None)


@app.post("/")
def place_order():
    form: Dict[str, str] = {
        "symbol": request.form.get("symbol", "").strip().upper(),
        "side": request.form.get("side", "BUY").strip().upper(),
        "type": request.form.get("type", "MARKET").strip().upper(),
        "qty": request.form.get("qty", "").strip(),
        "price": request.form.get("price", "").strip(),
    }

    summary: Dict[str, Any] = {
        "symbol": form["symbol"],
        "side": form["side"],
        "type": form["type"],
        "quantity": form["qty"],
        "price": form["price"],
    }

    try:
        quantity = _to_float(form["qty"], "Quantity")
        price = _to_float(form["price"], "Price")

        if quantity is None:
            raise ValueError("Quantity is required")

        service = OrderService()
        response = service.place_order(
            symbol=form["symbol"],
            side=form["side"],
            order_type=form["type"],
            quantity=quantity,
            price=price,
        )

        success = "Order placed successfully."
        return render_template("index.html", form=form, summary=summary, response=response, error=None, success=success)

    except Exception as exc:
        logging.exception("Order failed from web UI")
        return render_template("index.html", form=form, summary=summary, response=None, error=str(exc), success=None)


if __name__ == "__main__":
    app.run(debug=True)
