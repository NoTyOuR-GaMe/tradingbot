import logging
from bot.client import get_client

def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()

    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=float(quantity)
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=float(quantity),
                price=str(price),
                timeInForce="GTC"
            )

        logging.info(f"Order Success: {order}")

        return {
            "orderId": order.get("orderId"),
            "status": order.get("status"),
            "executedQty": order.get("executedQty"),
            "price": order.get("avgPrice", "N/A")
        }

    except Exception as e:
        logging.error(f"Order Failed: {str(e)}")
        return {"error": str(e)}