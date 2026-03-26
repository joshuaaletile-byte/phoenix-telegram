import requests
import time
import os

TOKEN = os.environ.get("BOT_TOKEN")
BASE = f"https://api.telegram.org/bot{TOKEN}"

AI_URL = "https://ph03nix-brain.onrender.com/send"

def send(chat_id, text):
    requests.post(f"{BASE}/sendMessage", json={
        "chat_id": chat_id,
        "text": text + "\n\n— PH03NIX —"
    })

def get_updates(offset=None):
    return requests.get(
        f"{BASE}/getUpdates",
        params={"timeout": 100, "offset": offset}
    ).json()

offset = None

print("🤖 Telegram bot started...")

while True:
    try:
        data = get_updates(offset)

        for item in data["result"]:
            offset = item["update_id"] + 1

            if "message" not in item:
                continue

            msg = item["message"].get("text", "")
            chat_id = item["message"]["chat"]["id"]
            user = item["message"]["from"].get("first_name", "User")

            # Send to your AI brain
            res = requests.post(AI_URL, json={
                "username": user,
                "message": msg
            }).json()

            reply = res.get("reply", "Thinking...")

            send(chat_id, reply)

        time.sleep(1)

    except Exception as e:
        print("Error:", e)
        time.sleep(5)
