import csv
import os
from datetime import datetime


class TradeLogger:

    def __init__(self):

        os.makedirs("logs", exist_ok=True)

        self.filename = "logs/trades.csv"

        if not os.path.exists(self.filename):

            with open(
                self.filename,
                "w",
                newline=""
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "timestamp",
                    "signal_time",
                    "symbol",
                    "side",
                    "size",
                    "entry_reference",
                    "stop_loss",
                    "take_profit",
                    "body_percent",
                    "status",
                    "response"
                ])

    def log_trade(self, trade):

        with open(
            self.filename,
            "a",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                datetime.utcnow().isoformat(),
                trade.get("signal_time"),
                trade.get("symbol"),
                trade.get("side"),
                trade.get("size"),
                trade.get("entry_reference"),
                trade.get("stop_loss"),
                trade.get("take_profit"),
                trade.get("body_percent"),
                trade.get("status"),
                str(trade.get("response"))
            ])