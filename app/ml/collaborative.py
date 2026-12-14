import numpy as np
from sklearn.neighbors import NearestNeighbors

class CollaborativeRecommender:
    def __init__(self, neighbors=5):
        self.neighbors=neighbors; self.user_ids=[]; self.book_ids=[]; self.matrix=None; self.model=None
    def fit(self, ratings):
        self.user_ids=sorted({r.user_id for r in ratings}); self.book_ids=sorted({r.book_id for r in ratings})
        if not self.user_ids or not self.book_ids: self.matrix=np.zeros((0,0)); return self
        ui={u:i for i,u in enumerate(self.user_ids)}; bi={b:i for i,b in enumerate(self.book_ids)}
        self.matrix=np.zeros((len(ui),len(bi)),dtype=float)
        for r in ratings: self.matrix[ui[r.user_id],bi[r.book_id]]=r.rating
        if len(self.user_ids)>1:
            self.model=NearestNeighbors(metric="cosine",algorithm="brute",n_neighbors=min(self.neighbors+1,len(self.user_ids))).fit(self.matrix)
        return self
    def recommend(self,user_id,k=10):
        if self.matrix is None or user_id not in self.user_ids or self.model is None: return []
        idx=self.user_ids.index(user_id)
        distances,indices=self.model.kneighbors(self.matrix[idx:idx+1])
        neighbors=[i for i in indices[0] if i!=idx]
        if not neighbors: return []
        scores=self.matrix[neighbors].mean(axis=0)
        seen=set(np.where(self.matrix[idx]>0)[0])
        order=np.argsort(scores)[::-1]
        return [{"book_id":self.book_ids[i],"score":float(scores[i]/5.0)} for i in order if i not in seen and scores[i]>0][:k]
