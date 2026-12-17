from config import LIVE_TRADING, SYMBOL
from delta_api import DeltaAPI


class OrderManager:

    def __init__(self):

        self.api = DeltaAPI()

    def execute_trade(self, signal, size):

        side = signal["side"]

        stop_loss = signal["stop_loss"]
        take_profit = signal["take_profit"]

        if not LIVE_TRADING:

            print("\n========== PAPER TRADE ==========")

            print("Symbol:", SYMBOL)
            print("Side:", side)
            print("Size:", size)
            print("Reference entry:", signal["entry_reference"])
            print("Stop Loss:", stop_loss)
            print("Take Profit:", take_profit)

            print("LIVE_TRADING is false.")
            print("No order has been placed.")

            print("================================\n")

            return {
                "status": "PAPER",
                "side": side,
                "size": size
            }

        print("LIVE ORDER REQUEST")

        response = self.api.place_market_order(
            SYMBOL,
            side,
            size,
            stop_loss,
            take_profit
        )

        print("Delta order response:", response)

        return response