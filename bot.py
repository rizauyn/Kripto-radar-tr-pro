import os
import time
import requests
from datetime import datetime

TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

BASE_URL = "https://www.trbinance.com"

def telegram_gonder(mesaj):
    if not TOKEN or not CHAT_ID:
        print("Telegram bilgileri eksik!")
        return

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": mesaj
    }, timeout=15)

def piyasa_verisi():
    url = BASE_URL + "/open/v1/market/ticker"
    cevap = requests.get(url, timeout=15)
    cevap.raise_for_status()
    return cevap.json()

def tara():
    veri = piyasa_verisi()
    print("Piyasa verisi alındı:", datetime.now())

    # İlk aşamada API bağlantısını doğruluyoruz.
    telegram_gonder("KRİPTO RADAR TR PRO çalışıyor. Piyasa verisi alındı.")

if __name__ == "__main__":
    tara()
