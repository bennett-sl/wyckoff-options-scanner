# test free data sources until one works, run before trying project
import requests
import datetime

TICKER = "MSFT"
DAYS = 30

def test_yahoo_chart():
    print("\n=== Testing Yahoo chart API ===")
    try:
        end = datetime.datetime.now()
        start = end - datetime.timedelta(days=DAYS + 10)
        url = (
            f"https://query1.finance.yahoo.com/v8/finance/chart/{TICKER}"
            f"?period1={int(start.timestamp())}&period2={int(end.timestamp())}&interval=1d"
        )
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        print("Status:", r.status_code)
        if r.status_code == 200:
            data = r.json()
            result = data["chart"]["result"][0]
            print("Rows:", len(result.get("timestamp", [])))
            print("SUCCESS")
            return True
        print("Failed")
    except Exception as e:
        print("Error:", type(e).__name__, e)
    return False

def test_stooq():
    print("\n=== Testing Stooq ===")
    try:
        url = f"https://stooq.com/q/d/l/?s={TICKER.lower()}.us&i=d"
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        print("Status:", r.status_code)
        print("First 200 chars:", r.text[:200])
        if r.status_code == 200 and "Date" in r.text:
            print("SUCCESS")
            return True
        print("Failed (blocked or bad format)")
    except Exception as e:
        print("Error:", type(e).__name__, e)
    return False

def test_yahoo_csv():
    print("\n=== Testing old Yahoo CSV ===")
    try:
        end = datetime.datetime.now()
        start = end - datetime.timedelta(days=DAYS + 10)
        url = (
            f"https://query1.finance.yahoo.com/v7/finance/download/{TICKER}"
            f"?period1={int(start.timestamp())}&period2={int(end.timestamp())}&interval=1d&events=history"
        )
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        print("Status:", r.status_code)
        if r.status_code == 200:
            print("SUCCESS")
            return True
        print("Failed")
    except Exception as e:
        print("Error:", type(e).__name__, e)
    return False

if __name__ == "__main__":
    print("Testing data sources for", TICKER)
    results = {
        "yahoo_chart": test_yahoo_chart(),
        "stooq": test_stooq(),
        "yahoo_csv": test_yahoo_csv(),
    }
    print("\n=== SUMMARY ===")
    for name, ok in results.items():
        print(f"{name}: {'WORKS' if ok else 'FAIL'}")