import os
import time
import requests


def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise ValueError("TELEGRAM_BOT_TOKEN environment variable is missing")

    api_url = f"https://api.telegram.org/bot{token}"
    offset = None
    session = requests.Session()
    print("Bot started...")

    while True:
        try:
            params = {"timeout": 30}
            if offset is not None:
                params["offset"] = offset

            response = session.get(f"{api_url}/getUpdates", params=params, timeout=40)
            response.raise_for_status()
            data = response.json()

            if data.get("ok"):
                for update in data.get("result", []):
                    offset = update["update_id"] + 1
                    message = update.get("message")
                    if message and "text" in message:
                        chat_id = message["chat"]["id"]
                        text = message["text"]
                        reply = f"أهلاً بك! لقد أرسلت: {text}"
                        post_res = session.post(
                            f"{api_url}/sendMessage",
                            json={"chat_id": chat_id, "text": reply},
                            timeout=15,
                        )
                        post_res.raise_for_status()

            time.sleep(1)

        except requests.exceptions.RequestException as err:
            print(f"Network error, retrying in 5s: {err}")
            time.sleep(5)
