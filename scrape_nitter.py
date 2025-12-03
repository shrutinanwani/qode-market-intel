import requests
from bs4 import BeautifulSoup
import time, random, re

NITTER_INSTANCES = [
    "https://nitter.net",
    "https://nitter.pw",
    "https://nitter.privacydev.net",
]

HASHTAGS = ["nifty50", "sensex", "intraday", "banknifty"]

def scrape_nitter():
    tweets = []

    for tag in HASHTAGS:
        print(f"\n=== Scraping #{tag} ===")
        url = f"{NITTER_INSTANCES[0]}/search?f=tweets&q=%23{tag}"

        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "lxml")

        tweet_cards = soup.select("div.timeline-item")

        for card in tweet_cards:
            try:
                content = card.select_one(".tweet-content").get_text(" ", strip=True)
                username = card.select_one(".username").get_text(strip=True)
                timestamp = card.select_one("span.tweet-date > a")["title"]

                hashtags = re.findall(r"#\w+", content)
                mentions = re.findall(r"@\w+", content)

                likes = card.select_one(".icon-heart + span")
                likes = likes.get_text(strip=True) if likes else "0"

                retweets = card.select_one(".icon-retweet + span")
                retweets = retweets.get_text(strip=True) if retweets else "0"

                tweets.append({
                    "username": username,
                    "timestamp": timestamp,
                    "content": content,
                    "likes": likes,
                    "retweets": retweets,
                    "hashtags": hashtags,
                    "mentions": mentions
                })
            except:
                continue

        time.sleep(random.uniform(1, 2))

    return tweets

if __name__ == "__main__":
    data = scrape_nitter()
    print(f"\nCollected {len(data)} tweets")
    for t in data[:5]:
        print(t)

