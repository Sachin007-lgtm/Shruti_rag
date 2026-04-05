from __future__ import annotations

from langchain_huggingface import HuggingFaceEmbeddings


def get_embedding_model(
    provider: str,
    model_name: str,
    dimensions: int | None = None,
):
    provider_norm = provider.strip().lower()

    if provider_norm in {"hf", "huggingface"}:
        # HF_TOKEN is automatically picked up from environment
        # No need to pass it explicitly - HuggingFace libraries handle it
        return HuggingFaceEmbeddings(model_name=model_name)

    if provider_norm in {"openai", "openai-compatible"}:
        try:
            from langchain_openai import OpenAIEmbeddings
        except ImportError as exc:
            raise ImportError(
                "OpenAI embeddings selected, but 'langchain-openai' is not installed. "
                "Install it with: pip install langchain-openai"
            ) from exc

        kwargs = {"model": model_name}
        if dimensions:
            kwargs["dimensions"] = dimensions
        return OpenAIEmbeddings(**kwargs)

    raise ValueError(f"Unsupported embedding provider: {provider}")
