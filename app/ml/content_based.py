import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.ml.preprocessing import book_document

class ContentRecommender:
    def __init__(self, max_features=10000):
        self.vectorizer=TfidfVectorizer(stop_words="english", max_features=max_features, ngram_range=(1,2))
        self.matrix=None; self.book_ids=[]
    def fit(self, books):
        books=list(books); self.book_ids=[b.id for b in books]
        docs=[book_document(b) for b in books]
        self.matrix=self.vectorizer.fit_transform(docs) if docs and any(docs) else None
        return self
    def recommend(self, book_id, k=10):
        if self.matrix is None or book_id not in self.book_ids: return []
        idx=self.book_ids.index(book_id)
        scores=cosine_similarity(self.matrix[idx],self.matrix).ravel()
        ranked=np.argsort(scores)[::-1]
        return [{"book_id":self.book_ids[i],"score":float(scores[i])} for i in ranked if self.book_ids[i]!=book_id][:k]
