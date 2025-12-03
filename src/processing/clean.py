# src/processing/clean.py
import re
import emoji

def clean_text(text):
    if text is None:
        return ""
    # replace emojis with text
    text = emoji.demojize(text)
    # remove urls
    text = re.sub(r"http\S+", "", text)
    # keep alphanum, @ # and spaces
    text = re.sub(r"[^A-Za-z0-9@#\s]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

