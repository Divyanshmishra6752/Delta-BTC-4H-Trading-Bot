import time
import pandas as pd

from config import SYMBOL, RESOLUTION
from delta_api import DeltaAPI


class MarketData:

    def __init__(self):
        self.api = DeltaAPI()

    def get_latest_candles(self):

        end = int(time.time())
        start = end - (30 * 24 * 60 * 60)

        response = self.api.get_candles(
            SYMBOL,
            RESOLUTION,
            start,
            end
        )

        candles = response.get("result", [])

        if not candles:
            raise RuntimeError("No candle data returned by Delta.")

        df = pd.DataFrame(candles)

        df["time"] = pd.to_datetime(
            df["time"],
            unit="s",
            utc=True
        )

        df = df.sort_values("time").reset_index(drop=True)

        for column in ["open", "high", "low", "close"]:
            df[column] = pd.to_numeric(df[column])

        return df

    def get_last_closed_candle(self):

        df = self.get_latest_candles()

        # Current candle may still be forming.
        # Use the previous candle only.
        if len(df) < 2:
            raise RuntimeError("Not enough candle data.")

        return df.iloc[-2]