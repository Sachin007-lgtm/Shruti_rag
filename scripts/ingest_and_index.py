from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from rag_app.chunking import chunk_documents
from rag_app.config import AppConfig
from rag_app.embeddings import get_embedding_model
from rag_app.ingestion import load_domain_documents
from rag_app.vectorstores import build_store_name, build_vectorstore


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest docs and build vector indexes.")
    parser.add_argument("--config", required=True, help="Path to YAML config")
    parser.add_argument("--chunk-size", type=int, default=None, help="Optional override for single chunk size")
    args = parser.parse_args()

    load_dotenv()
    config = AppConfig.from_yaml(args.config)

    documents = load_domain_documents(config.raw_data_dir)
    print(f"Loaded {len(documents)} documents from {config.raw_data_dir}")

    embedding_model = get_embedding_model(
        provider=config.embedding_provider,
        model_name=config.embedding_model,
        dimensions=config.embedding_dimensions,
    )

    chunk_sizes = [args.chunk_size] if args.chunk_size else config.chunk_sizes

    for chunk_size in chunk_sizes:
        chunks = chunk_documents(
            documents=documents,
            chunk_size=chunk_size,
            chunk_overlap=config.chunk_overlap,
        )
        store_name = build_store_name(config.system_name, chunk_size)

        build_vectorstore(
            backend=config.vector_backend,
            documents=chunks,
            embedding_model=embedding_model,
            persist_base_dir=config.vectorstore_base_dir,
            store_name=store_name,
            collection_name=config.vector_collection,
        )
        print(
            f"Indexed {len(chunks)} chunks | backend={config.vector_backend} | "
            f"chunk_size={chunk_size} | store={store_name}"
        )


if __name__ == "__main__":
    main()
