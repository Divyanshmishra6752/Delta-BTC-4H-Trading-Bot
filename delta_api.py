import time
import json
import hmac
import hashlib
import requests

from config import API_KEY, API_SECRET, BASE_URL


class DeltaAPI:

    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")
        self.session = requests.Session()

    def _signature(self, method, timestamp, path, query_string, body):
        message = (
            method.upper()
            + timestamp
            + path
            + query_string
            + body
        )

        return hmac.new(
            API_SECRET.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()

    def request(self, method, path, params=None, payload=None, private=False):

        params = params or {}
        payload = payload or {}

        query_string = requests.compat.urlencode(params)

        body = json.dumps(
            payload,
            separators=(",", ":")
        ) if payload else ""

        url = self.base_url + path

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "BTC4H-Python-Bot"
        }

        if private:
            timestamp = str(int(time.time()))

            signature = self._signature(
                method,
                timestamp,
                path,
                query_string,
                body
            )

            headers.update({
                "api-key": API_KEY,
                "signature": signature,
                "timestamp": timestamp
            })

        response = self.session.request(
            method=method,
            url=url,
            params=params,
            data=body if body else None,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        result = response.json()

        if result.get("success") is False:
            raise RuntimeError(f"Delta API error: {result}")

        return result

    def get_candles(self, symbol, resolution, start, end):

        return self.request(
            "GET",
            "/v2/history/candles",
            params={
                "symbol": symbol,
                "resolution": resolution,
                "start": start,
                "end": end
            }
        )

    def get_products(self):

        return self.request(
            "GET",
            "/v2/products"
        )

    def place_market_order(
        self,
        symbol,
        side,
        size,
        stop_loss,
        take_profit
    ):

        payload = {
            "product_symbol": symbol,
            "size": size,
            "side": side,
            "order_type": "market_order",
            "bracket_stop_loss_price": str(stop_loss),
            "bracket_take_profit_price": str(take_profit),
            "bracket_stop_trigger_method": "mark_price"
        }

        return self.request(
            "POST",
            "/v2/orders",
            payload=payload,
            private=True
        )

    def get_positions(self):

        return self.request(
            "GET",
            "/v2/positions",
            private=True
        )