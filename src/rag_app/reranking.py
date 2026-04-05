from __future__ import annotations

from sentence_transformers import CrossEncoder


class CrossEncoderReranker:
    def __init__(self, model_name: str, top_n: int = 3) -> None:
        self.model = CrossEncoder(model_name)
        self.top_n = top_n

    def rerank(self, query: str, docs: list):
        if not docs:
            return docs
        pairs = [[query, d.page_content] for d in docs]
        scores = self.model.predict(pairs)
        ranked = sorted(zip(docs, scores), key=lambda x: float(x[1]), reverse=True)
        return [doc for doc, _ in ranked[: self.top_n]]
