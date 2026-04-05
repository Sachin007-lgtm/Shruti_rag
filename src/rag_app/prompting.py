from __future__ import annotations


def format_context(docs: list) -> str:
    blocks = []
    for i, d in enumerate(docs, start=1):
        source = d.metadata.get("source", "unknown")
        blocks.append(f"[Context {i}] Source: {source}\n{d.page_content}")
    return "\n\n".join(blocks)


def build_prompt(query: str, domain: str, style: str, docs: list) -> str:
    context_text = format_context(docs)

    style_instruction = {
        "concise": "Answer briefly and directly.",
        "detailed": "Answer with structured detail and include key points.",
        "exam": "Answer in a student-friendly way with bullet points and examples.",
    }.get(style, "Answer clearly and accurately.")

    return (
        f"You are a domain-specific assistant for {domain}.\n"
        "Use ONLY the retrieved context below.\n"
        "If the answer is not present, say you do not have enough information from the provided knowledge base.\n"
        "Cite source paths from the context entries you used.\n\n"
        f"{style_instruction}\n\n"
        f"User Question: {query}\n\n"
        "Retrieved Context:\n"
        f"{context_text}\n\n"
        "Final Answer:"
    )
