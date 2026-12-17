from config import MIN_BODY_PERCENT, MAX_BODY_PERCENT, RR_RATIO


class Strategy:

    def analyze(self, candle):

        open_price = float(candle["open"])
        close_price = float(candle["close"])
        high_price = float(candle["high"])
        low_price = float(candle["low"])

        body_percent = (
            abs(close_price - open_price)
            / open_price
        ) * 100

        if not (
            MIN_BODY_PERCENT < body_percent < MAX_BODY_PERCENT
        ):
            return None

        if close_price > open_price:

            side = "buy"
            entry_reference = close_price
            stop_loss = low_price

            risk = entry_reference - stop_loss

            if risk <= 0:
                return None

            take_profit = (
                entry_reference + risk * RR_RATIO
            )

        elif close_price < open_price:

            side = "sell"
            entry_reference = close_price
            stop_loss = high_price

            risk = stop_loss - entry_reference

            if risk <= 0:
                return None

            take_profit = (
                entry_reference - risk * RR_RATIO
            )

        else:
            return None

        return {
            "side": side,
            "signal_time": str(candle["time"]),
            "entry_reference": entry_reference,
            "stop_loss": stop_loss,
            "take_profit": take_profit,
            "risk_distance": risk,
            "body_percent": body_percent
        }