import time
import traceback

from config import SYMBOL, LIVE_TRADING

from market_data import MarketData
from strategy import Strategy
from risk_manager import RiskManager
from order_manager import OrderManager
from position_manager import PositionManager
from telegram_alerts import TelegramAlerts
from trade_logger import TradeLogger


def main():

    market_data = MarketData()
    strategy = Strategy()
    risk_manager = RiskManager()
    order_manager = OrderManager()
    position_manager = PositionManager()
    telegram = TelegramAlerts()
    logger = TradeLogger()

    last_processed_candle = None

    print("===================================")
    print("Delta BTCUSDT 4H Trading Bot")
    print("Symbol:", SYMBOL)
    print("Live trading:", LIVE_TRADING)
    print("===================================")

    telegram.send(
        "BTC 4H Bot started.\n"
        f"Symbol: {SYMBOL}\n"
        f"Live trading: {LIVE_TRADING}"
    )

    while True:

        try:

            candle = market_data.get_last_closed_candle()

            candle_time = str(candle["time"])

            if candle_time == last_processed_candle:

                time.sleep(60)
                continue

            last_processed_candle = candle_time

            print("\nNew closed candle:", candle_time)

            signal = strategy.analyze(candle)

            if signal is None:

                print("No valid signal.")
                continue

            print("Signal:", signal)

            # Prevent adding another position if one is already open.
            # In paper mode, this check is skipped.
            if LIVE_TRADING:

                if position_manager.has_open_position(SYMBOL):

                    print(
                        "Existing position found. "
                        "Skipping new signal."
                    )

                    continue

            valid, size = risk_manager.validate_trade(signal)

            if not valid:
                continue

            response = order_manager.execute_trade(
                signal,
                size
            )

            trade = {
                "signal_time": signal["signal_time"],
                "symbol": SYMBOL,
                "side": signal["side"],
                "size": size,
                "entry_reference": signal["entry_reference"],
                "stop_loss": signal["stop_loss"],
                "take_profit": signal["take_profit"],
                "body_percent": signal["body_percent"],
                "status": "SUBMITTED" if LIVE_TRADING else "PAPER",
                "response": response
            }

            logger.log_trade(trade)

            telegram.send(
                "BTC 4H Trade Signal\n\n"
                f"Symbol: {SYMBOL}\n"
                f"Side: {signal['side'].upper()}\n"
                f"Size: {size}\n"
                f"Reference Entry: {signal['entry_reference']}\n"
                f"SL: {signal['stop_loss']}\n"
                f"TP: {signal['take_profit']}\n"
                f"Body: {signal['body_percent']:.2f}%\n"
                f"Mode: {'LIVE' if LIVE_TRADING else 'PAPER'}"
            )

        except Exception as error:

            print("BOT ERROR:", error)

            traceback.print_exc()

            telegram.send(
                f"BTC Bot Error:\n{error}"
            )

        time.sleep(60)


if __name__ == "__main__":

    main()