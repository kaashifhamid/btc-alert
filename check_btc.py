import requests, time, os

THRESHOLD = float(os.environ.get("BTC_THRESHOLD", 80000))
NTFY_TOPIC = os.environ.get("NTFY_TOPIC", "my-btc-alerts")
CHECK_EVERY = 60  # seconds

def get_price():
    r = requests.get("https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT")
    return float(r.json()["price"])

def push_notify(price):
    requests.post(f"https://ntfy.sh/{NTFY_TOPIC}",
        data=f"BTC dropped to ${price:,.2f}!",
        headers={"Title": "Bitcoin Alert", "Priority": "urgent"})
    print(f"Alert sent! BTC at ${price:,.2f}")

alerted = False
print("BTC price monitor started...")

while True:
    try:
        price = get_price()
        print(f"BTC: ${price:,.2f} | Threshold: ${THRESHOLD:,.2f}")
        
        if price < THRESHOLD and not alerted:
            push_notify(price)
            alerted = True
        elif price >= THRESHOLD:
            alerted = False

    except Exception as e:
        print(f"Error: {e}")
        
    time.sleep(CHECK_EVERY)
