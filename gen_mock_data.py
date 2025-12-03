import pandas as pd, random, datetime, os
os.makedirs("data/processed", exist_ok=True)
users = [f"user{str(i).zfill(3)}" for i in range(1,501)]
tags = ["#nifty50","#sensex","#intraday","#banknifty"]
topics = ["market", "stocks", "banking", "trading", "calls", "technical", "support", "resistance"]
rows = []
now = datetime.datetime.utcnow()
for i in range(2000):
    user = random.choice(users)
    t = now - datetime.timedelta(minutes=random.randint(0, 60*24))
    tag = random.choice(tags)
    # create varied text, some in Hinglish (simple) and some emojis
    if random.random() < 0.12:
        content = f"{tag} market lag rha hai, sell karna chahiye? {random.choice(['🔥','📉','🤔'])}"
    else:
        content = f"{tag} {random.choice(['bullish','bearish','sideways'])} on {random.choice(topics)}. Signal {random.uniform(-1,1):.2f}"
    if random.random() < 0.08:
        content += " " + random.choice(["@broker", "@trader", "@investor"])
    likes = random.randint(0,800)
    rt = random.randint(0,200)
    rows.append({
        "username": user,
        "timestamp": t.isoformat(),
        "content": content,
        "likes": likes,
        "retweets": rt,
        "hashtags": [tag],
        "mentions": [] if "@" not in content else [m for m in content.split() if m.startswith("@")]
    })
df = pd.DataFrame(rows)
df.to_parquet("data/processed/mock_tweets.parquet", index=False)
print("Saved mock dataset with", len(df), "rows -> data/processed/mock_tweets.parquet")
