# src/processing/store.py
import pandas as pd
import os

def save_parquet(data, fname="tweets.parquet"):
    os.makedirs("data/processed", exist_ok=True)
    df = pd.DataFrame(data)
    df.to_parquet(f"data/processed/{fname}", index=False)
    return df

