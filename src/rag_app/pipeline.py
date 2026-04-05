from __future__ import annotations

from rag_app.config import AppConfig
from rag_app.embeddings import get_embedding_model
from rag_app.llm import generate_answer, get_llm_client
from rag_app.prompting import build_prompt
from rag_app.reranking import CrossEncoderReranker
from rag_app.vectorstores import build_retriever, build_store_name, load_vectorstore


class RAGPipeline:
    def __init__(self, config: AppConfig, chunk_size: int) -> None:
        self.config = config
        self.chunk_size = chunk_size

        self.embedding_model = get_embedding_model(
            provider=config.embedding_provider,
            model_name=config.embedding_model,
            dimensions=config.embedding_dimensions,
        )

        store_name = build_store_name(config.system_name, chunk_size)
        self.db = load_vectorstore(
            backend=config.vector_backend,
            embedding_model=self.embedding_model,
            persist_base_dir=config.vectorstore_base_dir,
            store_name=store_name,
            collection_name=config.vector_collection,
        )

        self.retriever = build_retriever(
            db=self.db,
            top_k=config.retrieval_top_k,
            search_type=config.retrieval_search_type,
        )

        self.reranker = (
            CrossEncoderReranker(config.reranker_model, config.reranker_top_n)
            if config.reranker_enabled
            else None
        )

        self.llm = get_llm_client(
            provider=config.llm_provider,
            model_name=config.llm_model,
            temperature=config.llm_temperature,
            max_tokens=config.llm_max_tokens,
        )

    def answer(self, query: str) -> dict:
        retrieved_docs = self.retriever.invoke(query)

        if self.reranker:
            final_docs = self.reranker.rerank(query, retrieved_docs)
        else:
            final_docs = retrieved_docs

        prompt = build_prompt(
            query=query,
            domain=self.config.domain,
            style=self.config.prompt_style,
            docs=final_docs,
        )
        answer_text = generate_answer(self.llm, prompt)

        sources = [d.metadata.get("source", "unknown") for d in final_docs]

        return {
            "question": query,
            "answer": answer_text,
            "sources": sources,
            "retrieved_count": len(retrieved_docs),
            "used_count": len(final_docs),
        }
