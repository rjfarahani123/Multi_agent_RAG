from typing import List, Dict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class HybridRetriever:
    def __init__(self, chunks: List[Dict]):
        self.chunks = chunks
        self.texts = [c["text"] for c in chunks]

        self.vectorizer = TfidfVectorizer()
        self.embeddings = self.vectorizer.fit_transform(self.texts)

    def retrieve(self, query: str, k: int = 3) -> List[Dict]:
        query_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(query_vec, self.embeddings)[0]

        top_indices = np.argsort(sims)[::-1][:k]

        results = []
        for idx in top_indices:
            chunk = self.chunks[idx].copy()
            chunk["score"] = float(sims[idx])
            results.append(chunk)

        return results
