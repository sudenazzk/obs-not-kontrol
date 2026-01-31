import requests
from bs4 import BeautifulSoup
import os

# =====================
# ORTAM DEĞİŞKENLERİ
# =====================
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
OBS_USERNAME = os.getenv("OBS_USERNAME")
OBS_PASSWORD = os.getenv("OBS_PASSWORD")

# =====================
# AYARLAR
# =====================
OBS_BASE_URL = "https://obs.kkude.edu.tr"
DERS_ADI = "Bitirme"

def telegram(mesaj):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": mesaj
    })

def main():
    session = requests.Session()

    session.post(
        OBS_BASE_URL + "/login",
        data={
            "username": OBS_USERNAME,
            "password": OBS_PASSWORD
        }
    )

    r = session.get(OBS_BASE_URL + "/notlar")
    soup = BeautifulSoup(r.text, "html.parser")
    text = soup.get_text()

    if DERS_ADI in text and "—" not in text:
        telegram("🎉 Bitirme dersi notun OBS’ye girildi!")

if __name__ == "__main__":
    main()
