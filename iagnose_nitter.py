cat > diagnose_nitter.py <<'PY'
import requests, os, time
from bs4 import BeautifulSoup

INSTANCES = [
    "https://nitter.net",
    "https://nitter.pw",
    "https://nitter.privacydev.net",
    "https://nitter.ca",
    "https://nitter.snopyta.org",
    "https://nitter.eu.org"
]

TAG = "nifty50"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
}

os.makedirs("debug", exist_ok=True)

selectors = [
    "div.timeline-item",
    "div.tweet",
    "div.tweet-box",
    "div.timeline > div",   # generic timeline container children
    "article",              # fallback generic
    "div.card",             # other possible container names
]

for inst in INSTANCES:
    url = f"{inst}/search?f=tweets&q=%23{TAG}"
    print("\n===", inst, "===>", url)
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        print("status:", r.status_code, "len:", len(r.text))
        fname = "debug/nitter_" + inst.replace("https://","").replace("/","_") + ".html"
        with open(fname, "w", encoding="utf-8") as f:
            f.write(r.text)
        print("saved html ->", fname)

        soup = BeautifulSoup(r.text, "lxml")
        for sel in selectors:
            found = soup.select(sel)
            print(f" selector '{sel}' -> {len(found)} nodes")
        # quick content sniff
        text_snip = soup.get_text("\n", strip=True)[:800]
        print(" page text head:\n", text_snip[:500].replace("\n"," ") )
    except Exception as e:
        print("ERROR:", e)
    time.sleep(1.2)
PY

