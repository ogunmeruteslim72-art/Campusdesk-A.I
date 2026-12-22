from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class PassageRetriever:
    def fit(self, passages):
        self.passages = passages
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform([p["text"] for p in passages])
        return self

    def search(self, query, top_k=3, intent=None):
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix)[0]
        ranked = sorted(zip(scores, self.passages), key=lambda x: x[0], reverse=True)
        return [{"score": float(s), **p} for s, p in ranked[:top_k]]
