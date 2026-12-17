from delta_api import DeltaAPI


class PositionManager:

    def __init__(self):
        self.api = DeltaAPI()

    def get_positions(self):

        try:

            response = self.api.get_positions()

            return response.get("result", [])

        except Exception as error:

            print("Unable to fetch positions:", error)

            return []

    def has_open_position(self, symbol):

        positions = self.get_positions()

        for position in positions:

            if position.get("product_symbol") == symbol:

                size = float(position.get("size", 0))

                if size != 0:
                    return True

        return False
    