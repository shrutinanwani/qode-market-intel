from src.processing.clean import clean_text
from src.processing.store import save_parquet
from src.processing.dedupe import dedupe
from src.analysis.tfidf_vectorizer import build_vectors
from src.analysis.signals import build_signal
import pandas as pd
import os, sys

def load_input():
    # priority: raw_tweets.parquet -> mock_tweets.parquet -> scrape via selenium (not attempted)
    candidates = [
        "data/processed/raw_tweets.parquet",
        "data/processed/mock_tweets.parquet"
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                df = pd.read_parquet(p)
                if len(df) > 0:
                    print(f"Using input file: {p} with {len(df)} rows")
                    return df
                else:
                    print(f"Found {p} but it is empty.")
            except Exception as e:
                print("Error reading", p, e)
    print("No valid input parquet found. Exiting.")
    sys.exit(1)

def main():
    df = load_input()

    # cleaning
    df['content'] = df['content'].astype(str).apply(clean_text)

    # dedupe
    df = dedupe(df)
    print("After dedupe:", len(df))

    # vectors
    vectors, tfidf = build_vectors(df["content"].astype(str).tolist())
    print("Built TF-IDF with shape:", vectors.shape)

    # signals
    df2 = build_signal(df, vectors)
    os.makedirs("data/processed", exist_ok=True)
    save_parquet(df2.to_dict(orient="records"), "final_output.parquet")
    print("Saved data/processed/final_output.parquet (rows: {})".format(len(df2)))

if __name__ == "__main__":
    main()
