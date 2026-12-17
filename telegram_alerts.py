import requests

from config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID


class TelegramAlerts:

    def send(self, message):

        if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
            print("Telegram is not configured.")
            return

        url = (
            f"https://api.telegram.org/bot"
            f"{TELEGRAM_TOKEN}/sendMessage"
        )

        payload = {
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message
        }

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=15
            )

            response.raise_for_status()

        except Exception as error:
            print("Telegram error:", error)