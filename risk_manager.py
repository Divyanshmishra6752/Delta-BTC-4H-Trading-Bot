from config import (
    STARTING_EQUITY,
    INITIAL_SIZE,
    SIZE_INCREMENT,
    EQUITY_STEP,
    RISK_LIMIT_PERCENT
)


class RiskManager:

    def __init__(self):
        self.equity = STARTING_EQUITY

    def calculate_size(self):

        equity_growth = max(
            0,
            self.equity - STARTING_EQUITY
        )

        increments = int(
            equity_growth // EQUITY_STEP
        )

        size = (
            INITIAL_SIZE
            + increments * SIZE_INCREMENT
        )

        return round(size, 8)

    def validate_trade(self, signal):

        size = self.calculate_size()

        estimated_risk = (
            signal["risk_distance"] * size
        )

        max_allowed_risk = (
            self.equity * RISK_LIMIT_PERCENT / 100
        )

        if estimated_risk > max_allowed_risk:

            print(
                f"TRADE BLOCKED: Risk ${estimated_risk:.2f} "
                f"exceeds limit ${max_allowed_risk:.2f}"
            )

            return False, size

        return True, size

    def update_equity(self, new_equity):

        self.equity = float(new_equity)