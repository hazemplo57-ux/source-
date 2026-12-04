import os
import time
import requests

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
API_URL = f"https://api.telegram.org/bot{TOKEN}"


def main():
    if not TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN environment variable is missing")

    offset = None
    print("Bot started...")

    while True:
        params = {"timeout": 30}
        if offset is not None:
            params["offset"] = offset

        response = requests.get(f"{API_URL}/getUpdates", params=params, timeout=40)
        data = response.json()

        if data.get("ok"):
            for update in data.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message")
                if message and "text" in message:
                    chat_id = message["chat"]["id"]
                    text = message["text"]
                    reply = f"أهلاً بك! لقد أرسلت: {text}"
                    requests.post(
                        f"{API_URL}/sendMessage",
                        json={"chat_id": chat_id, "text": reply},
                        timeout=15,
                    )
        time.sleep(1)


if __name__ == "__main__":
    main()