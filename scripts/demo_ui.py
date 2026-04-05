from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from rag_app.config import AppConfig
from rag_app.pipeline import RAGPipeline
from rag_app.prompting import format_context

load_dotenv()

st.set_page_config(
    page_title="RAG University Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🎓 University Course Assistant - RAG Comparison Demo")

st.markdown(
    """
Compare two RAG system configurations side-by-side. 
Select configurations, chunk size, and ask a question about university courses.
"""
)

config_options = {
    "Config A (FAISS + FLAN-T5 Base + HF embeddings)": "configs/config_a_university_faiss_llama.yaml",
    "Config B (Chroma + FLAN-T5 Small + BGE embeddings)": "configs/config_b_university_chroma_gemma.yaml",
}

st.sidebar.markdown("### Configuration & Query Settings")

col1, col2 = st.sidebar.columns(2)
with col1:
    config_a_name = st.selectbox(
        "Select Config A",
        list(config_options.keys()),
        index=0,
    )
with col2:
    config_b_name = st.selectbox(
        "Select Config B",
        list(config_options.keys()),
        index=1,
    )

chunk_sizes = [250, 400, 700]
selected_chunk_size = st.sidebar.selectbox(
    "Chunk Size",
    chunk_sizes,
    index=1,
)

user_question = st.sidebar.text_area(
    "Enter your question:",
    value="What minimum attendance is needed in CS101?",
    height=100,
)

run_button = st.sidebar.button(
    "🚀 Run Query & Compare",
    use_container_width=True,
)

if run_button and user_question.strip():
    config_a_path = str(ROOT / config_options[config_a_name])
    config_b_path = str(ROOT / config_options[config_b_name])

    try:
        with st.spinner("Loading pipelines..."):
            config_a = AppConfig.from_yaml(config_a_path)
            config_b = AppConfig.from_yaml(config_b_path)

            pipeline_a = RAGPipeline(config=config_a, chunk_size=selected_chunk_size)
            pipeline_b = RAGPipeline(config=config_b, chunk_size=selected_chunk_size)

        with st.spinner("Querying Config A..."):
            result_a = pipeline_a.answer(user_question)

        with st.spinner("Querying Config B..."):
            result_b = pipeline_b.answer(user_question)

        st.success("✅ Both configurations processed successfully!")

        col_a, col_b = st.columns(2)

        with col_a:
            st.markdown("### **Config A: FAISS + FLAN-T5 Base**")
            st.markdown(f"**Model:** {config_a.embedding_model} + {config_a.llm_model}")
            st.markdown(f"**Vector DB:** {config_a.vector_backend}")
            st.markdown(f"**Reranking:** {'Yes' if config_a.reranker_enabled else 'No'}")

            st.markdown("#### Retrieved Documents")
            retrieved_a = pipeline_a.retriever.invoke(user_question)
            for i, doc in enumerate(retrieved_a, 1):
                source = doc.metadata.get("source", "unknown")
                st.markdown(f"**[Doc {i}]** {source}")
                st.caption(doc.page_content[:250] + "..." if len(doc.page_content) > 250 else doc.page_content)

            st.markdown("#### Generated Prompt")
            with st.expander("View full prompt", expanded=False):
                prompt_a = (
                    f"Domain: {config_a.domain}\n\n"
                    f"Context:\n{format_context(retrieved_a)}\n\n"
                    f"Question: {user_question}"
                )
                st.code(prompt_a, language="markdown")

            st.markdown("#### Answer")
            st.info(result_a["answer"])

            st.markdown("#### Metrics")
            st.metric("Retrieved Count", result_a["retrieved_count"])
            st.metric("Used Count (after rerank)", result_a["used_count"])

        with col_b:
            st.markdown("### **Config B: Chroma + FLAN-T5 Small**")
            st.markdown(f"**Model:** {config_b.embedding_model} + {config_b.llm_model}")
            st.markdown(f"**Vector DB:** {config_b.vector_backend}")
            st.markdown(f"**Reranking:** {'Yes' if config_b.reranker_enabled else 'No'}")

            st.markdown("#### Retrieved Documents")
            retrieved_b = pipeline_b.retriever.invoke(user_question)
            for i, doc in enumerate(retrieved_b, 1):
                source = doc.metadata.get("source", "unknown")
                st.markdown(f"**[Doc {i}]** {source}")
                st.caption(doc.page_content[:250] + "..." if len(doc.page_content) > 250 else doc.page_content)

            st.markdown("#### Generated Prompt")
            with st.expander("View full prompt", expanded=False):
                prompt_b = (
                    f"Domain: {config_b.domain}\n\n"
                    f"Context:\n{format_context(retrieved_b)}\n\n"
                    f"Question: {user_question}"
                )
                st.code(prompt_b, language="markdown")

            st.markdown("#### Answer")
            st.info(result_b["answer"])

            st.markdown("#### Metrics")
            st.metric("Retrieved Count", result_b["retrieved_count"])
            st.metric("Used Count (after rerank)", result_b["used_count"])

        st.markdown("---")
        st.markdown("### Comparison Summary")
        comparison_data = {
            "Metric": ["Vector DB", "Embedding Model", "LLM", "Reranking", "Retrieved Docs", "Final Docs Used"],
            "Config A": [
                config_a.vector_backend,
                config_a.embedding_model.split("/")[-1],
                config_a.llm_model,
                "Yes" if config_a.reranker_enabled else "No",
                result_a["retrieved_count"],
                result_a["used_count"],
            ],
            "Config B": [
                config_b.vector_backend,
                config_b.embedding_model.split("/")[-1],
                config_b.llm_model,
                "Yes" if config_b.reranker_enabled else "No",
                result_b["retrieved_count"],
                result_b["used_count"],
            ],
        }

        import pandas as pd
        df_comparison = pd.DataFrame(comparison_data)
        st.table(df_comparison)

    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        st.info(
            "Make sure you have indexed at least one configuration:\n"
            "`python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml`"
        )

else:
    st.info("👈 Enter a question and click 'Run Query & Compare' to start.")
    st.markdown(
        """
        ### How to Use:
        1. **Select configurations** to compare (A and B)
        2. **Choose chunk size** (250, 400, or 700 tokens)
        3. **Type your question** about university courses
        4. **Click "Run Query & Compare"** to see results side-by-side
        
        ### Features Displayed:
        - ✅ Retrieved documents for each config
        - ✅ Full prompt construction
        - ✅ LLM-generated answers
        - ✅ Side-by-side comparison of metrics
        
        ### Prerequisites:
        First, build indexes:
        ```bash
        python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml
        python scripts/ingest_and_index.py --config configs/config_b_university_chroma_gemma.yaml
        ```
        """
    )
