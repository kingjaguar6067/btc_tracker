import urllib.request, json, datetime

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true"
try:
    with urllib.request.urlopen(url, timeout=10) as r:
        data = json.load(r)
    prix = data["bitcoin"]["usd"]
    var = data["bitcoin"]["usd_24h_change"]
    print(f"BTC : {prix} $ | 24h : {var:.2f}% | {datetime.datetime.now()}")
except Exception as e:
    print("Erreur :", e)
