import os
import requests

WEBHOOK = os.getenv("DISCORD_WEBHOOK")

def main():
    if not WEBHOOK:
        raise ValueError("Missing Discord Webhook")

    message = (
        "🤖 OG ASTD Banner Alert\n"
        "ระบบแจ้งเตือนเชื่อมต่อสำเร็จ!\n"
        "กำลังเตรียมระบบตรวจสอบ Banner"
    )

    response = requests.post(
        WEBHOOK,
        json={"content": message},
        timeout=20
    )

    response.raise_for_status()
    print("Discord notification sent!")

if __name__ == "__main__":
    main()
