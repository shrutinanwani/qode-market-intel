from src.scraper.selenium_scraper import TwitterScraper
import time, sys, os

s = TwitterScraper(headless=False)
try:
    print("Loading hashtag #nifty50...")
    s.load_hashtag("nifty50")
    time.sleep(5)

    print("Scrolling once...")
    s.scroll_once()
    time.sleep(3)

    print("Parsing tweets...")
    data = s.parse_tweets()
    print("Found tweets:", len(data))

    for i, t in enumerate(data[:5]):
        print(f"\n--- tweet {i+1} ---")
        for k, v in t.items():
            print(f"{k}: {v}")

    os.makedirs("debug", exist_ok=True)
    with open("debug/page_source.html", "w", encoding="utf-8") as f:
        f.write(s.driver.page_source)
    print("\nSaved page HTML to debug/page_source.html")

finally:
    s.close()
