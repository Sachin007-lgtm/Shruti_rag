# Assignment-1: RAG for Domain-Specific Question Answering

This project is a modular Retrieval-Augmented Generation (RAG) system built for academic experiments.
It supports:

- Document ingestion and preprocessing
- Multiple chunk sizes
- Multiple embedding providers (Hugging Face and OpenAI-compatible)
- Two vector databases (FAISS and Chroma)
- Retrieval + optional reranking
- Hugging Face text generation backends
- Comparative experiments across configurations

## 1) Quick Start

### Prerequisites

- Python 3.10+
- (Recommended) `venv`
- Internet access for first-time Hugging Face model downloads

### Setup

```bash
cd rag-assignment-1
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Copy environment template:

```bash
copy .env.example .env
```

## 2) Add Your Domain Data

Put your documents under:

- `data/raw/`

Supported file types:

- `.txt`, `.md`, `.pdf`

## 3) Build Indexes

Example with config A:

```bash
python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml
```

Example with config B:

```bash
python scripts/ingest_and_index.py --config configs/config_b_university_chroma_gemma.yaml
```

## 4) Launch Interactive UI (Demo & Comparison)

```bash
python -m streamlit run scripts/demo_ui.py
```

This opens an interactive UI where you can:
- Select 2 configurations to compare
- Enter a question
- View retrieved documents and prompts side-by-side
- Compare LLM answers in real-time

## 5) Ask Questions via CLI

```bash
python scripts/run_query.py --config configs/config_a_university_faiss_llama.yaml --chunk-size 400 --question "What is the attendance policy?"
```

## 6) Run Comparative Evaluation

1. Prepare evaluation set in `data/processed/eval_qa.jsonl`.
2. Run:

```bash
python scripts/run_experiments.py --configs configs/config_a_university_faiss_llama.yaml configs/config_b_university_chroma_gemma.yaml --qa-file data/processed/eval_qa.jsonl --chunk-sizes 250 400 700
```

Results are saved in `outputs/`.

## 7) Project Structure

```text
rag-assignment-1/
  configs/
  data/
    raw/
    processed/
    vectorstores/
  docs/
  outputs/
  scripts/
  src/rag_app/
```

## 8) Suggested Experimental Axes

- Chunk size: `250`, `400`, `700`
- Embeddings:
  - `sentence-transformers/all-MiniLM-L6-v2` (Hugging Face)
  - `BAAI/bge-small-en-v1.5` (Hugging Face)
- Vector DB:
  - `faiss`
  - `chroma`
- LLM:
  - `google/flan-t5-base`
  - `google/flan-t5-small`

## 9) Notes

- Hugging Face models download automatically on first use.
- This repository includes sample university-domain data so you can run the pipeline immediately.
