from bot.logging_config import setup_logging
import logging
import argparse

from bot.orders import place_order
setup_logging()
logging.info("CLI started")
parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

print("Order Request Summary")
print("Symbol:", args.symbol)
print("Side:", args.side)
print("Type:", args.type)
print("Quantity:", args.quantity)
print("Price:", args.price)

order = place_order(
    symbol=args.symbol,
    side=args.side,
    order_type=args.type,
    quantity=args.quantity,
    price=args.price
)

print("\nOrder Response:")
print("Order ID:", order.get("orderId"))
print("Status:", order.get("status"))
print("Executed Qty:", order.get("executedQty"))
print("Avg Price:", order.get("avgPrice"))