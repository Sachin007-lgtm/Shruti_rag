from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass
class AppConfig:
    system_name: str
    domain: str
    raw_data_dir: Path
    vectorstore_base_dir: Path
    chunk_sizes: list[int]
    chunk_overlap: int
    embedding_provider: str
    embedding_model: str
    embedding_dimensions: int | None
    vector_backend: str
    vector_collection: str
    retrieval_top_k: int
    retrieval_search_type: str
    reranker_enabled: bool
    reranker_model: str
    reranker_top_n: int
    llm_provider: str
    llm_model: str
    llm_temperature: float
    llm_max_tokens: int
    prompt_style: str

    @classmethod
    def from_yaml(cls, config_path: str | Path) -> "AppConfig":
        config_path = Path(config_path)
        with config_path.open("r", encoding="utf-8") as f:
            data: dict[str, Any] = yaml.safe_load(f)

        paths = data["paths"]
        chunking = data["chunking"]
        embedding = data["embedding"]
        vector_db = data["vector_db"]
        retrieval = data["retrieval"]
        reranker = data.get("reranker", {})
        llm = data["llm"]
        prompt = data["prompt"]

        return cls(
            system_name=data["system_name"],
            domain=data["domain"],
            raw_data_dir=Path(paths["raw_data_dir"]),
            vectorstore_base_dir=Path(paths["vectorstore_base_dir"]),
            chunk_sizes=list(chunking["chunk_sizes"]),
            chunk_overlap=int(chunking["chunk_overlap"]),
            embedding_provider=embedding["provider"],
            embedding_model=embedding["model_name"],
            embedding_dimensions=embedding.get("dimensions"),
            vector_backend=vector_db["backend"],
            vector_collection=vector_db.get("collection_name", "default_collection"),
            retrieval_top_k=int(retrieval["top_k"]),
            retrieval_search_type=retrieval.get("search_type", "similarity"),
            reranker_enabled=bool(reranker.get("enabled", False)),
            reranker_model=reranker.get("model_name", "cross-encoder/ms-marco-MiniLM-L-6-v2"),
            reranker_top_n=int(reranker.get("top_n", 3)),
            llm_provider=llm["provider"],
            llm_model=llm["model_name"],
            llm_temperature=float(llm.get("temperature", 0.2)),
            llm_max_tokens=int(llm.get("max_tokens", 512)),
            prompt_style=prompt.get("style", "concise"),
        )
