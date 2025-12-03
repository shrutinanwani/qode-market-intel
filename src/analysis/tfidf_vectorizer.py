# src/analysis/tfidf_vectorizer.py
from sklearn.feature_extraction.text import TfidfVectorizer

def build_vectors(texts, max_features=2000):
    tfidf = TfidfVectorizer(max_features=max_features, stop_words='english')
    vectors = tfidf.fit_transform(texts)
    return vectors, tfidf

