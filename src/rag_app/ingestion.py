from __future__ import annotations

from pathlib import Path
import re

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def _clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _load_text_or_markdown(path: Path) -> list[Document]:
    loader = TextLoader(str(path), encoding="utf-8")
    docs = loader.load()
    for d in docs:
        d.page_content = _clean_text(d.page_content)
        d.metadata["source"] = str(path)
    return docs


def _load_pdf(path: Path) -> list[Document]:
    loader = PyPDFLoader(str(path))
    docs = loader.load()
    for d in docs:
        d.page_content = _clean_text(d.page_content)
        d.metadata["source"] = str(path)
    return docs


def load_domain_documents(raw_dir: str | Path) -> list[Document]:
    raw_path = Path(raw_dir)
    if not raw_path.exists():
        raise FileNotFoundError(f"Raw data directory not found: {raw_path}")

    documents: list[Document] = []
    for path in sorted(raw_path.rglob("*")):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix in {".txt", ".md"}:
            documents.extend(_load_text_or_markdown(path))
        elif suffix == ".pdf":
            documents.extend(_load_pdf(path))

    if not documents:
        raise ValueError(f"No supported files found in: {raw_path}")

    for idx, doc in enumerate(documents):
        doc.metadata["doc_id"] = idx

    return documents
