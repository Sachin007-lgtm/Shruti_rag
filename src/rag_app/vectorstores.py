from __future__ import annotations

from pathlib import Path

from langchain_core.vectorstores import VectorStoreRetriever
from langchain_community.vectorstores import FAISS, Chroma

from rag_app.utils import ensure_dir, slugify


def build_store_name(system_name: str, chunk_size: int) -> str:
    return f"{slugify(system_name)}__chunk_{chunk_size}"


def build_vectorstore(
    backend: str,
    documents,
    embedding_model,
    persist_base_dir: str | Path,
    store_name: str,
    collection_name: str,
):
    backend_norm = backend.strip().lower()
    base_dir = ensure_dir(persist_base_dir)
    store_dir = base_dir / store_name

    if backend_norm == "faiss":
        db = FAISS.from_documents(documents=documents, embedding=embedding_model)
        db.save_local(str(store_dir))
        return db

    if backend_norm == "chroma":
        ensure_dir(store_dir)
        db = Chroma.from_documents(
            documents=documents,
            embedding=embedding_model,
            persist_directory=str(store_dir),
            collection_name=collection_name,
        )
        return db

    raise ValueError(f"Unsupported vector DB backend: {backend}")


def load_vectorstore(
    backend: str,
    embedding_model,
    persist_base_dir: str | Path,
    store_name: str,
    collection_name: str,
):
    backend_norm = backend.strip().lower()
    base_dir = Path(persist_base_dir)
    store_dir = base_dir / store_name

    if backend_norm == "faiss":
        return FAISS.load_local(
            str(store_dir),
            embeddings=embedding_model,
            allow_dangerous_deserialization=True,
        )

    if backend_norm == "chroma":
        return Chroma(
            persist_directory=str(store_dir),
            embedding_function=embedding_model,
            collection_name=collection_name,
        )

    raise ValueError(f"Unsupported vector DB backend: {backend}")


def build_retriever(db, top_k: int, search_type: str = "similarity") -> VectorStoreRetriever:
    stype = search_type.lower()
    if stype not in {"similarity", "mmr"}:
        stype = "similarity"
    return db.as_retriever(search_type=stype, search_kwargs={"k": top_k})
