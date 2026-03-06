import logging
from bot.client import get_client

def place_order(symbol, side, order_type, quantity, price=None):

    client = get_client()

    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    print("Sending request to Binance:", params)
    logging.info(f"Sending request to Binance: {params}")

    try:
        order = client.futures_create_order(**params)

        print("Raw Binance Response:", order)
        logging.info(f"Binance response: {order}")

        return order

    except Exception as e:
        print("API Error:", e)
        logging.error(f"API Error: {e}")
        return {}