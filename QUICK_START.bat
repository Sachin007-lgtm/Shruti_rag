@echo off
REM Quick-start guide for RAG Assignment

echo.
echo ============================================================
echo RAG ASSIGNMENT - QUICK START EXECUTION GUIDE
echo ============================================================
echo.

:STEP1
echo [STEP 1] Activate Virtual Environment
echo.
echo Run this command:
echo   .venv\Scripts\activate.bat
echo.
echo Expected: Command prompt shows "(.venv)" prefix
echo.
pause
echo Continuing...
echo.

:STEP2
echo [STEP 2] Prepare Your University Documents
echo.
echo IMPORTANT: Create and fill these folders with your documents:
echo   
echo   📁 data/documents_input/
echo      ├── course_syllabus.pdf  (or .txt, .md)
echo      ├── course_schedule.txt
echo      ├── course_faq.txt
echo      └── grading_rubric.pdf
echo.
echo Supported file types: .pdf, .txt, .md
echo.
echo ⚠️  SKIP THIS STEP if you just want to test the system
echo.
pause
echo Continuing...
echo.

:STEP3
echo [STEP 3] Run Document Indexing - CONFIG A (Fast)
echo.
echo Command:
echo   python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml --chunk-size 200
echo.
echo What it does: Downloads models, indexes documents, builds FAISS database
echo Expected time: 1-2 minutes
echo Expected output: "Index saved to data/vectorstores/config_a_200/"
echo.
pause
echo Running indexing for Config A...
cd "c:\Users\sachi\Desktop\GEN AI\rag-assignment-1"
.venv\Scripts\activate.bat
python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml --chunk-size 200
echo.
echo ✅ Config A indexing complete!
echo.
pause
echo.

:STEP4
echo [STEP 4] Run Document Indexing - CONFIG B (Accurate)
echo.
echo Command:
echo   python scripts/ingest_and_index.py --config configs/config_b_university_chroma_gemma.yaml --chunk-size 500
echo.
echo What it does: Indexes documents with Chroma DB, larger embeddings, larger chunks
echo Expected time: 2-3 minutes
echo Expected output: "Index saved to data/vectorstores/config_b_500/"
echo.
pause
echo Running indexing for Config B...
python scripts/ingest_and_index.py --config configs/config_b_university_chroma_gemma.yaml --chunk-size 500
echo.
echo ✅ Config B indexing complete!
echo.
pause
echo.

:STEP5
echo [STEP 5] Launch Interactive Streamlit UI
echo.
echo Command:
echo   python -m streamlit run scripts/demo_ui.py
echo.
echo What it does: Opens web interface at http://localhost:8501
echo Features:
echo   - Side-by-side comparison of both configs
echo   - Interactive query testing
echo   - Retrieved documents display
echo   - Answer generation
echo   - Metrics comparison
echo.
pause
echo Launching Streamlit UI...
echo.
python -m streamlit run scripts/demo_ui.py
echo.

:STEP6
echo [STEP 6] (OPTIONAL) Run Batch Evaluation
echo.
echo First, create Q&A test file: data/processed/eval_qa.jsonl
echo Each line should be JSON:
echo   {"question": "What is the attendance policy?", "gold_answer": "...", "source": "syllabus.pdf"}
echo.
echo Command:
echo   python scripts/run_experiments.py --configs configs/config_a_university_faiss_llama.yaml configs/config_b_university_chroma_gemma.yaml --qa-file data/processed/eval_qa.jsonl --chunk-sizes 200 300 400 500
echo.
pause
echo.

:END
echo ============================================================
echo 📚 NEXT: View your results and write the report!
echo ============================================================
echo.
echo Generated files:
echo   results/config_a_summary.md
echo   results/config_b_summary.md
echo.
echo Then fill in: docs/experimental_report_template.md
echo.
pause
