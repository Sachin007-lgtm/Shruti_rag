# Experimental Analysis Report Template (8-10 Pages)

## 1. Title and Abstract
- Project title
- 150-250 word abstract summarizing objective, methods, key results

## 2. Introduction
- Problem context: hallucination and domain mismatch in LLMs
- Why RAG for domain-specific QA
- Assignment objectives and scope

## 3. System Design
### 3.1 Architecture Overview
- Ingestion
- Chunking
- Embedding
- Vector store retrieval
- Prompt construction
- LLM generation

### 3.2 Data Source and Domain
- Domain selected (e.g., university assistant)
- Number and types of documents
- Data preparation notes

## 4. Methodology
### 4.1 Chunking Strategy
- Tested chunk sizes and overlap
- Rationale for choices

### 4.2 Embedding Models
- Config A embedding model + dimension
- Config B embedding model + dimension
- Expected trade-offs

### 4.3 Vector Databases
- FAISS setup
- Chroma setup
- Index persistence and retrieval settings

### 4.4 Prompt Engineering
- Prompt template design
- Source citation strategy
- Fallback behavior when context is insufficient

### 4.5 LLM Choices
- LLM in Config A (e.g., LLaMA-3.1)
- LLM in Config B (e.g., Gemma-3)

## 5. Experimental Setup
- Hardware and runtime environment
- Number of test questions
- Evaluation metrics (EM, token F1, retrieval hit)

## 6. Results
- Table: per-configuration metrics
- Table: impact of chunk size
- Example outputs with screenshots

## 7. Discussion
- Why one config performed better
- Error analysis (retrieval misses, generation issues)
- Practical limitations

## 8. Conclusion and Future Work
- Summary of outcomes
- Planned improvements (hybrid search, query rewrite, metadata filtering)

## 9. Appendix
- Command snippets used
- Configuration files
- Extra examples
