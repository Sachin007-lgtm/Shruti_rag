# RAG UI Demo - Quick Start Guide

## What This UI Does

Interactive web-based interface to:
- Compare 2 RAG configurations side-by-side in real-time
- View retrieved documents for each configuration
- See the full prompt construction
- Compare LLM-generated answers
- Visualize system architecture differences

## Step-by-Step Setup

### 1. Install Dependencies

```bash
cd rag-assignment-1
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Build Vector Indexes (First Time Only)

You **must** index both configurations before using the UI:

```bash
# Config A: FAISS + FLAN-T5 Base + HuggingFace embeddings
python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml

# Config B: Chroma + FLAN-T5 Small + BGE embeddings
python scripts/ingest_and_index.py --config configs/config_b_university_chroma_gemma.yaml
```

This creates persistent vector indexes in `data/vectorstores/`.

### 3. Launch the UI

```bash
python -m streamlit run scripts/demo_ui.py
```

Browser will open automatically to `http://localhost:8501/`

## UI Features

### Sidebar Controls
- **Select Config A**: Choose first RAG configuration
- **Select Config B**: Choose second RAG configuration (for comparison)
- **Chunk Size**: Selection between 250, 400, 700 tokens
- **Question Input**: Text area to enter your query
- **Run Query & Compare**: Button to execute both pipelines

### Main Display (Two-Column Layout)

#### Column A (Config A)
- Configuration details (model, vector DB, reranking status)
- Retrieved documents with source and preview
- Full prompt (expandable)
- LLM-generated answer
- Metrics (retrieved count, final docs used)

#### Column B (Config B)
- Same layout as Column A for comparison
- Different configuration setup highlighted

#### Comparison Table
- Side-by-side metrics
- Vector DB backend comparison
- Embedding model comparison
- LLM model comparison
- Reranking status

## Example Queries

Try asking:
- "What minimum attendance is needed in CS101?"
- "How many assignments are there?"
- "What is the late penalty for assignments?"
- "What is the final exam weight?"
- "Which week has the midterm?"

## Troubleshooting

### "Error: Vectorstore not found"
→ Run indexing scripts first (Step 2 above)

### "Module not found: rag_app"
→ Make sure you're in the project root directory: `cd rag-assignment-1`

### UI doesn't open automatically
→ Manually open browser: `http://localhost:8501/`

### Streamlit not found
→ Ensure `pip install -r requirements.txt` is run in activated `.venv`

## Using Custom Documents

1. Place your university documents in: `data/documents_input/`
2. Update config files to point to that folder
3. Re-run indexing scripts
4. Refresh the UI (Streamlit will auto-reload)

## Performance Notes

- First query may take 10-30 seconds (models download/load on first use)
- Subsequent queries are faster
- Embedding generation is the slowest step
- FLAN-T5 Small is typically faster than FLAN-T5 Base

## Next: Batch Evaluation

For automatic evaluation on multiple questions, use:

```bash
python scripts/run_experiments.py \
  --configs configs/config_a_university_faiss_llama.yaml configs/config_b_university_chroma_gemma.yaml \
  --qa-file data/processed/eval_qa.jsonl \
  --chunk-sizes 250 400 700
```

Results in `outputs/experiment_summary_*.csv`
