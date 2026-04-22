import argparse
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:
        validate_order(args.side, args.type, args.quantity, args.price)

        print("\nOrder Request:")
        print(vars(args))

        result = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\nOrder Response:")
        print(result)

        if "error" in result:
            print("Order Failed")
        else:
            print("Order Successful")

    except Exception as e:
        print("Error:", str(e))

if __name__ == "__main__":
    main()