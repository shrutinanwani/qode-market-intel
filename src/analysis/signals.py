# src/analysis/signals.py
import numpy as np
import pandas as pd

def build_signal(df, vectors):
    df = df.copy()
    # numeric conversions with fallback
    try:
        df["likes"] = pd.to_numeric(df["likes"], errors="coerce").fillna(0)
        df["retweets"] = pd.to_numeric(df["retweets"], errors="coerce").fillna(0)
    except:
        df["likes"] = 0
        df["retweets"] = 0

    df["eng_score"] = df["likes"] * 0.7 + df["retweets"] * 1.2
    # placeholder sentiment (replace with real sentiment model later)
    np.random.seed(42)
    sentiment = np.random.uniform(-1, 1, len(df))
    df["sentiment"] = sentiment

    vec_sums = vectors.sum(axis=1)
    # normalize safely
    vec_sums = np.array(vec_sums).reshape(-1).astype(float)
    if vec_sums.max() == 0:
        vec_norm = vec_sums
    else:
        vec_norm = vec_sums / (vec_sums.max())

    df["signal"] = 0.5 * df["sentiment"] + 0.3 * (df["eng_score"] / (df["eng_score"].max() if df["eng_score"].max()!=0 else 1)) + 0.2 * vec_norm
    return df

