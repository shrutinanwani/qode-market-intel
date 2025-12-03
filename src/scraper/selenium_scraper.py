from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time, random, re

class TwitterScraper:
    def __init__(self, headless=True, user_data_dir=None):
        opts = Options()
        if headless:
            # headless=new works on newer Chrome; headless may be False for visible
            opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--disable-gpu")
        opts.add_argument("--window-size=1200,900")
        opts.add_argument("user-agent=Mozilla/5.0 (Macintosh) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36")
        # Optionally use a custom profile directory (commented by default)
        if user_data_dir:
            opts.add_argument(f"--user-data-dir={user_data_dir}")

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=opts)

    def load_hashtag(self, tag):
        url = f"https://twitter.com/search?q=%23{tag}&f=live"
        self.driver.get(url)
        time.sleep(random.uniform(2.5, 5.0))

    def scroll_once(self):
        # scroll a bit with JS to load new content
        self.driver.execute_script("window.scrollBy(0, window.innerHeight * 0.9);")
        # random pause to mimic human
        time.sleep(random.uniform(1.0, 3.0))

    def parse_tweets(self):
        """
        Robust parser - tries multiple fallbacks to extract tweet text and metadata.
        """
        tweets = self.driver.find_elements(By.XPATH, '//article')
        data = []
        for t in tweets:
            try:
                timestamp = None
                try:
                    time_el = t.find_element(By.TAG_NAME, "time")
                    timestamp = time_el.get_attribute("datetime")
                except:
                    timestamp = None

                content = ""
                try:
                    content = t.find_element(By.XPATH, './/div[@data-testid="tweetText"]').text
                except:
                    try:
                        content = t.find_element(By.XPATH, './/div[@lang]').text
                    except:
                        content = t.text

                username = None
                try:
                    username = t.find_element(By.XPATH, './/div[@dir="ltr"]//span[contains(text(),"@")]').text
                except:
                    try:
                        username = t.find_element(By.XPATH, './/div[@role="link"]//span').text
                    except:
                        username = None

                likes = 0
                retweets = 0
                replies = 0
                try:
                    # find engagement buttons and try to parse numbers
                    els = t.find_elements(By.XPATH, './/div[@data-testid]')
                    for e in els:
                        aria = e.get_attribute("aria-label") or ""
                        txt = e.text or ""
                        # extract digits from aria-label if present
                        nums = re.findall(r"\\d+", aria.replace(",", ""))
                        if "like" in aria.lower() or "like" in txt.lower():
                            if nums:
                                likes = int(nums[-1])
                        if "retweet" in aria.lower() or "retweet" in txt.lower():
                            if nums:
                                retweets = int(nums[-1])
                        if "reply" in aria.lower() or "reply" in txt.lower():
                            if nums:
                                replies = int(nums[-1])
                except:
                    pass

                hashtags = re.findall(r"#\\w+", content or "")
                mentions = re.findall(r"@\\w+", content or "")

                data.append({
                    "username": username,
                    "timestamp": timestamp,
                    "content": content,
                    "likes": likes,
                    "retweets": retweets,
                    "replies": replies,
                    "hashtags": hashtags,
                    "mentions": mentions
                })
            except Exception:
                continue
        return data

    def close(self):
        try:
            self.driver.quit()
        except:
            pass
