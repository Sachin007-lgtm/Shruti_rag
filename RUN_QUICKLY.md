# 🚀 Quick Execution Guide - Run Your RAG System

## TL;DR - Copy & Paste Commands

```bash
# 1️⃣ Activate environment
.venv\Scripts\activate.bat

# 2️⃣ Index Config A (Fast) - ~1 minute
python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml --chunk-size 200

# 3️⃣ Index Config B (Accurate) - ~2 minutes  
python scripts/ingest_and_index.py --config configs/config_b_university_chroma_gemma.yaml --chunk-size 500

# 4️⃣ Launch UI
python -m streamlit run scripts/demo_ui.py

# 5️⃣ (Optional) Run Evaluation
python scripts/run_experiments.py --configs configs/config_a_university_faiss_llama.yaml configs/config_b_university_chroma_gemma.yaml --qa-file data/processed/eval_qa.jsonl --chunk-sizes 200 400 500
```

---

## Detailed Step-by-Step

### Prerequisites ✅
- ✅ HF token integrated (already done!)
- ✅ All dependencies installed (already done!)
- ✅ Virtual environment ready (already done!)

### Step 1: Open Command Prompt
```bash
cd "c:\Users\sachi\Desktop\GEN AI\rag-assignment-1"
```

### Step 2: Activate Virtual Environment
```bash
.venv\Scripts\activate.bat
```

**Expected Output:**
```
(.venv) C:\Users\sachi\Desktop\GEN AI\rag-assignment-1>
```

### Step 3: Prepare Documents (Required)

Create folder and add your university documents:
```
📁 data/
  └── documents_input/
      ├── course_syllabus.pdf        (or .txt or .md)
      ├── course_schedule.txt
      ├── course_faq.md
      └── grading_policies.txt
```

**Supported formats:** `.pdf`, `.txt`, `.md`

**If no documents yet:** The system will still work but will return no results. You can test with empty indexes first.

### Step 4: Index Configuration A (Speed-Optimized)

```bash
python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml --chunk-size 200
```

**What happens:**
1. Loads documents from `data/documents_input/`
2. Splits into 200-token chunks
3. Creates embeddings (all-MiniLM model)
4. Builds FAISS index
5. Saves to `data/vectorstores/config_a_200/`

**Expected Output:**
```
Loading documents from: data/documents_input/
Found X documents
Chunking with size 200...
Building embeddings...
Building FAISS index...
Index saved to data/vectorstores/config_a_200/

✅ Indexing complete!
```

**Time:** 1-2 minutes (longer if many large documents)

### Step 5: Index Configuration B (Accuracy-Optimized)

```bash
python scripts/ingest_and_index.py --config configs/config_b_university_chroma_gemma.yaml --chunk-size 500
```

**What happens:**
- Same as Step 4 but with:
  - Larger chunks (500 tokens)
  - Better embeddings (all-mpnet-base)
  - Chroma database instead of FAISS

**Expected Output:**
```
Loading documents from: data/documents_input/
Found X documents
Chunking with size 500...
Building embeddings...
Building Chroma index...
Persisting to: data/vectorstores/config_b_500/

✅ Indexing complete!
```

**Time:** 2-3 minutes (larger models take longer)

### Step 6: Launch Interactive Streamlit UI ⭐

```bash
python -m streamlit run scripts/demo_ui.py
```

**Expected Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

  Press CTRL+C to stop the server
```

**Your browser should automatically open.** If not:
- Open: `http://localhost:8501`
- Or click the URL in terminal

**What You Can Do:**
1. **Select Configuration:** Choose Config A or B from sidebar
2. **Enter Question:** Type a question about your course
3. **Submit Query:** Press Enter or click Submit
4. **See Results:**
   - Retrieved documents on the left
   - Answer on the right
   - Full prompt (expandable)
   - Metrics comparison

**Test Questions:**
- "What is the attendance policy?"
- "When is the final exam?"
- "How is the grade calculated?"
- "What are office hours?"

### Step 7: (Optional) Run Batch Evaluation

❗ **Only after you have test Q&A data prepared**

**First, create test data file:**
```
📁 data/
  └── processed/
      └── eval_qa.jsonl
```

**Content format (one per line):**
```json
{"question": "What is the attendance policy?", "gold_answer": "Attend all lectures unless medically unable", "source": "syllabus.pdf"}
{"question": "How much is the final exam?", "gold_answer": "30% of total grade", "source": "syllabus.pdf"}
{"question": "When are office hours?", "gold_answer": "Tuesday and Thursday 2-4 PM", "source": "schedule.txt"}
```

**Run evaluation:**
```bash
python scripts/run_experiments.py \
  --configs configs/config_a_university_faiss_llama.yaml configs/config_b_university_chroma_gemma.yaml \
  --qa-file data/processed/eval_qa.jsonl \
  --chunk-sizes 200 400 500
```

**What it does:**
- Tests both configs with your Q&A data
- Compares across different chunk sizes
- Generates metrics (F1, Exact Match, Retrieval Hit)
- Creates result CSV and markdown files

**Expected Output Files:**
```
📁 results/
  ├── config_a_results.csv
  ├── config_a_summary.md
  ├── config_b_results.csv
  └── config_b_summary.md
```

**Time:** 5-10 minutes (depends on question count)

---

## 📊 Generated Results

After running indexing and evaluation, you'll have:

```
📁 data/
  ├── documents_input/          ← Your input documents
  ├── vectorstores/
  │   ├── config_a_200/         ← FAISS index
  │   └── config_b_500/         ← Chroma index
  └── processed/
      └── eval_qa.jsonl         ← Test Q&A data

📁 results/
  ├── config_a_summary.md       ← Metrics for Config A
  └── config_b_summary.md       ← Metrics for Config B
```

---

## 🐛 Troubleshooting

### "No module found" error
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Streamlit won't open browser
- Manually go to: `http://localhost:8501`
- Or use different port: `streamlit run scripts/demo_ui.py --server.port 8502`

### "Vector index not found"
- Make sure you indexed both configs BEFORE launching UI
- Check that `data/vectorstores/config_a_200/` and `config_b_500/` exist

### Models taking forever to download
- First run downloads ~1GB of models (FLAN-T5 + embeddings)
- Subsequent runs are fast (cached)
- Be patient! ☕

### Out of memory/CUDA errors
- This is normal on CPU
- System uses `faiss-cpu` automatically
- Slower but works fine (2-3 sec per query)

---

## ✅ Execution Checklist

- [ ] Virtual environment activated (.venv visible in prompt)
- [ ] Documents placed in `data/documents_input/`
- [ ] Config A indexed (output says "Index saved to config_a_200/")
- [ ] Config B indexed (output says "Index saved to config_b_500/")
- [ ] Streamlit UI launched (browser opened at localhost:8501)
- [ ] Tested both configs with sample queries
- [ ] Screenshots taken for report (if needed)
- [ ] Q&A evaluation data prepared (optional)
- [ ] Batch evaluation run and results generated
- [ ] Report filled in with results

---

## 🎯 What Happens Next

### For the Report:
1. Collect results from `results/` folder
2. Take screenshots from Streamlit UI
3. Fill in `docs/experimental_report_template.md`
4. Include comparison tables and conclusions
5. Generate PDF (optional)

### Key Metrics to extract:
- Token F1 Score (accuracy)
- Exact Match %
- Retrieval Hit %
- Inference time
- Model sizes

### Example report comparison:
```
| Metric | Config A | Config B |
|--------|----------|----------|
| Avg Token F1 | 0.68 | 0.76 |
| Inference Time | 0.7 sec | 2.5 sec |
| Model Size | 82M | 329M |
```

---

## 🚀 Full Execution Timeline

| Phase | Command | Time | Output |
|-------|---------|------|--------|
| Setup | `.venv\Scripts\activate.bat` | 1 sec | (.venv) prompt |
| Index A | `python scripts/ingest_and_index.py --config config_a...` | 1-2 min | config_a_200/ |
| Index B | `python scripts/ingest_and_index.py --config config_b...` | 2-3 min | config_b_500/ |
| UI Test | `python -m streamlit run scripts/demo_ui.py` | 10 min* | Interactive testing |
| Evaluation | `python scripts/run_experiments.py ...` | 5-10 min | CSV + Markdown |
| Report | Manual writing | 30-60 min | Final report |

*UI runs continuously until you press Ctrl+C

---

## 💡 Pro Tips

1. **Test in UI first** before batch evaluation → understand what's happening
2. **Screenshot important results** from UI for report
3. **Keep evaluation data small** (10-15 questions) for first run
4. **Use Ctrl+C** in terminal to stop Streamlit
5. **Check results folder** for experiment outputs

---

## 🎓 Next: Writing Your Report

After all tests complete, use this structure:

1. **Executive Summary** (200 words)
   - What you tested
   - Key finding (e.g., "Config B 11.8% more accurate")

2. **Method** (300 words)
   - Config A: MiniLM, FLAN-T5-small, 200 chunks, FAISS
   - Config B: MPNet, FLAN-T5-base, 500 chunks, Chroma
   - Why you chose these differences

3. **Results** (tables from results/)
   - Before/after metrics
   - Comparison tables

4. **Qualitative Analysis** (example queries)
   - What Config A answered
   - What Config B answered
   - Differences explained

5. **Conclusion**
   - Trade-offs discovered
   - Recommendations for deployment

See: `docs/STEPS_TO_REPORT.md` for detailed template

---

Ready? **Go to Step 1 and start executing!** 🚀
