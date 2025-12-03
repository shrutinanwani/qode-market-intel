from src.scraper.selenium_scraper import TwitterScraper
from src.processing.clean import clean_text
from src.processing.store import save_parquet
from src.processing.dedupe import dedupe
import time, random, os, pandas as pd

TAGS = ["nifty50", "sensex", "intraday", "banknifty"]

def run():
    os.makedirs("data/processed", exist_ok=True)
    # explicit full path to the profile copy
    profile_path = "/Users/hiteshnanwani/selenium-profile2"
    print("Using chrome profile copy:", profile_path)
    scraper = TwitterScraper(headless=False, user_data_dir=profile_path)
    all_data = []
    try:
        scraper.driver.get("https://twitter.com/home")
        input("If you see the logged-in home page in the opened browser window, press ENTER here to begin scraping...")
        for tag in TAGS:
            print("\\n=== Scraping #{0} ===".format(tag))
            scraper.load_hashtag(tag)
            for i in range(30):
                scraper.scroll_once()
                time.sleep(random.uniform(1.2,3.2))
                batch = scraper.parse_tweets()
                all_data.extend(batch)
                print(f"  #{tag} scroll {i+1}/30 — total collected: {len(all_data)}", end="\\r")
            print()
    finally:
        try:
            scraper.close()
        except:
            pass

    if not all_data:
        print("No tweets collected. Exiting without saving.")
        return

    for r in all_data:
        r["content"] = clean_text(r.get("content"))
    save_parquet(all_data, "raw_tweets.parquet")
    print("Saved raw tweets to data/processed/raw_tweets.parquet (rows before dedupe):", len(all_data))

    df = dedupe(pd.read_parquet("data/processed/raw_tweets.parquet"))
    save_parquet(df.to_dict(orient='records'), "raw_tweets_deduped.parquet")
    print("Saved raw_tweets_deduped.parquet (rows after dedupe):", len(df))

if __name__ == "__main__":
    run()
