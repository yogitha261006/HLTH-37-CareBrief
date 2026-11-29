from typing import List
from .schema import EvidenceCollection, EvidenceItem

try:
    from sentence_transformers import SentenceTransformer
    from sklearn.metrics.pairwise import cosine_similarity
    has_models = True
except ImportError:
    has_models = False

class EvidenceRetriever:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = None
        if has_models:
            self.model = SentenceTransformer(model_name)

    def retrieve_by_query(self, query: str, collection: EvidenceCollection, top_k: int = 3) -> List[EvidenceItem]:
        if not collection.items:
            return []
            
        if self.model is None:
            words = set(query.lower().split())
            scored = []
            for item in collection.items:
                score = sum(1 for w in words if w in item.text.lower())
                scored.append((score, item))
            scored.sort(key=lambda x: x[0], reverse=True)
            return [x[1] for x in scored[:top_k]]
            
        texts = [item.text for item in collection.items]
        embeddings = self.model.encode(texts)
        query_emb = self.model.encode([query])
        
        sims = cosine_similarity(query_emb, embeddings)[0]
        
        top_indices = sims.argsort()[-top_k:][::-1]
        
        return [collection.items[i] for i in top_indices]

    def retrieve_by_category(self, category: str, collection: EvidenceCollection) -> List[EvidenceItem]:
        return collection.get_by_category(category)
