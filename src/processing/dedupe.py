# src/processing/dedupe.py
def dedupe(df):
    if "username" in df.columns and "timestamp" in df.columns and "content" in df.columns:
        df = df.drop_duplicates(subset=["username", "timestamp", "content"])
    else:
        df = df.drop_duplicates()
    return df

