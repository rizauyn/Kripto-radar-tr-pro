import os
import requests
from datetime import datetime

TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

def telegram_gonder(mesaj):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": mesaj
    }, timeout=15).raise_for_status()

def piyasa_verisi():
    url = "https://api.binance.me/api/v1/klines"
    cevap = requests.get(url, params={
        "symbol": "BTCTRY",
        "interval": "1h",
        "limit": 2
    }, timeout=20)
    cevap.raise_for_status()
    return cevap.json()

def tara():
    veri = piyasa_verisi()

    if not isinstance(veri, list) or len(veri) == 0:
        raise Exception("Piyasa verisi boş geldi")

    mesaj = (
        "KRIPTO RADAR TR PRO\n"
        "Binance TR bağlantısı başarılı!\n"
        f"BTC/TRY son fiyat: {veri[-1][4]}\n"
        f"Saat: {datetime.now().strftime('%H:%M:%S')}\n"
        "Bağlantı testi tamamlandı."
    )

    telegram_gonder(mesaj)

if __name__ == "__main__":
    tara()
