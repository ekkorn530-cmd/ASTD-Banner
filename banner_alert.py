
import os
import json
import requests

DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK")
BANNER_API_URL = os.getenv("BANNER_API_URL")


def send_discord(message):
    if not DISCORD_WEBHOOK:
        raise ValueError("DISCORD_WEBHOOK is missing")

    response = requests.post(
        DISCORD_WEBHOOK,
        json={"content": message},
        timeout=20
    )
    response.raise_for_status()


def main():
    if not BANNER_API_URL:
        raise ValueError("BANNER_API_URL is missing")

    response = requests.get(BANNER_API_URL, timeout=20)
    response.raise_for_status()

    data = response.json()
    banners = data.get("banners", [])

    if not banners:
        print("No banners found.")
        return

    for banner in banners:
        name = banner.get("name", "Unknown")
        start = banner.get("start", "Unknown")
        end = banner.get("end", "Unknown")

        message = (
            "🎉 ASTD Banner Alert!\n"
            f"⭐ Banner: {name}\n"
            f"🕒 Start: {start}\n"
            f"⏰ End: {end}"
        )

        send_discord(message)
        print(f"Sent: {name}")


if __name__ == "__main__":
    main()
  
