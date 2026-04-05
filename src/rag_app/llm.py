from __future__ import annotations

import os
from langchain_core.messages import HumanMessage


class HuggingFaceTextGenerator:
    def __init__(self, model_name: str, temperature: float, max_tokens: int) -> None:
        try:
            from transformers import pipeline
        except ImportError as exc:
            raise ImportError(
                "Hugging Face generation selected, but 'transformers' is not installed. "
                "Install it with: pip install transformers"
            ) from exc

        # Get HF token from environment (optional, for gated models)
        hf_token = os.getenv("HF_TOKEN")

        # Some transformers versions do not expose "text2text-generation".
        # Fall back to "text-generation" for compatibility.
        try:
            self._generator = pipeline(
                task="text2text-generation",
                model=model_name,
                token=hf_token,
            )
        except Exception as exc:
            msg = str(exc).lower()
            if "unknown task text2text-generation" not in msg:
                raise
            self._generator = pipeline(
                task="text-generation",
                model=model_name,
                token=hf_token,
            )
        self.temperature = temperature
        self.max_tokens = max_tokens

    def invoke(self, messages):
        prompt = messages[-1].content if messages else ""
        result = self._generator(
            prompt,
            max_new_tokens=self.max_tokens,
            do_sample=self.temperature > 0,
            temperature=max(self.temperature, 1e-5),
        )
        text = result[0]["generated_text"] if result else ""
        return type("LLMResult", (), {"content": text})()


def get_llm_client(
    provider: str,
    model_name: str,
    temperature: float,
    max_tokens: int,
):
    p = provider.strip().lower()

    if p in {"huggingface", "hf", "transformers"}:
        return HuggingFaceTextGenerator(
            model_name=model_name,
            temperature=temperature,
            max_tokens=max_tokens,
        )

    if p in {"openai", "openai-compatible"}:
        try:
            from langchain_openai import ChatOpenAI
        except ImportError as exc:
            raise ImportError(
                "OpenAI LLM selected, but 'langchain-openai' is not installed. "
                "Install it with: pip install langchain-openai"
            ) from exc

        return ChatOpenAI(
            model=model_name,
            temperature=temperature,
            max_tokens=max_tokens,
        )

    raise ValueError(f"Unsupported LLM provider: {provider}")


def generate_answer(llm, prompt: str) -> str:
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content if hasattr(response, "content") else str(response)
