import os
import requests
from datetime import datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

today = datetime.utcnow().strftime("%Y-%m-%d")

# CPC Image URLs
IMG_610 = "https://www.cpc.ncep.noaa.gov/products/predictions/610day/610temp.new.gif"
IMG_814 = "https://www.cpc.ncep.noaa.gov/products/predictions/814day/814temp.new.gif"

def send_text(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": msg}, timeout=10)

def send_photo(photo_url, caption=""):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
    requests.post(
        url,
        data={"chat_id": CHAT_ID, "caption": caption, "photo": photo_url},
        timeout=10
    )

# ---- CPC MANUAL INPUT (Update if needed) ----
cpc_610 = "AN"   # AN / BN / NN
cpc_814 = "BN"   # AN / BN / NN

def ng_bias(a, b):
    if a == "AN" and b == "AN":
        return "🔥 STRONG BULLISH"
    if a == "BN" and b == "BN":
        return "❄️ STRONG BEARISH"
    if "AN" in [a, b] and "BN" not in [a, b]:
        return "📈 BULLISH"
    if "BN" in [a, b] and "AN" not in [a, b]:
        return "📉 BEARISH"
    return "⚖️ NEUTRAL / VOLATILE"

bias = ng_bias(cpc_610, cpc_814)

message = f"""
🔥 NATURAL GAS CPC BIAS 🔥
📅 {today}

6–10 Day Outlook : {cpc_610}
8–14 Day Outlook : {cpc_814}

📊 TRADING BIAS : {bias}

AN → Demand ↑
BN → Demand ↓
"""

# Send images + text
send_photo(IMG_610, "🖼️ CPC 6–10 Day Temperature Outlook")
send_photo(IMG_814, "🖼️ CPC 8–14 Day Temperature Outlook")
send_text(message)
