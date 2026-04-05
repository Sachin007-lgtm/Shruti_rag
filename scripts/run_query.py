from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from rag_app.config import AppConfig
from rag_app.pipeline import RAGPipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a single RAG query.")
    parser.add_argument("--config", required=True, help="Path to YAML config")
    parser.add_argument("--question", required=True, help="User question")
    parser.add_argument("--chunk-size", required=True, type=int, help="Chunk size index to load")
    args = parser.parse_args()

    load_dotenv()
    config = AppConfig.from_yaml(args.config)
    pipeline = RAGPipeline(config=config, chunk_size=args.chunk_size)

    result = pipeline.answer(args.question)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
