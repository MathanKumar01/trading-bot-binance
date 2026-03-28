import argparse
import json
import logging

from bot.logging_config import setup_logging
from bot.orders import OrderService


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Place Binance Futures testnet orders")

    parser.add_argument("--symbol", required=True, help="Example: BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP"], help="Order type")
    parser.add_argument("--qty", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT order")
    parser.add_argument("--stop_price", type=float, help="Required for STOP order")
    parser.add_argument("--yes", action="store_true", help="Skip confirmation prompt")

    return parser.parse_args()


def main() -> int:
    setup_logging()
    args = parse_args()

    print("\nOrder Request Summary")
    print("-------------------------")
    print(f"Symbol    : {args.symbol}")
    print(f"Side      : {args.side}")
    print(f"Type      : {args.type}")
    print(f"Quantity  : {args.qty}")
    if args.price is not None:
        print(f"Price     : {args.price}")
    if args.stop_price is not None:
        print(f"Stop Price: {args.stop_price}")

    if not args.yes:
        confirm = input("\nConfirm order? (yes/no): ").strip().lower()
        if confirm != "yes":
            print("Order canceled.")
            return 0

    try:
        service = OrderService()
        response = service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.qty,
            price=args.price,
            stop_price=args.stop_price,
        )

        print("\nSuccess: order placed")
        print("Order Response Details")
        print("-------------------------")
        print(f"orderId     : {response.get('orderId')}")
        print(f"status      : {response.get('status')}")
        print(f"executedQty : {response.get('executedQty')}")
        print(f"avgPrice    : {response.get('avgPrice')}")
        print("\nRaw Response")
        print(json.dumps(response, indent=2))
        return 0

    except Exception as exc:
        logging.exception("Order failed")
        print(f"\nError: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
