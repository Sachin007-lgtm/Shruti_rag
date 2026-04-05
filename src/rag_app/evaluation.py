from __future__ import annotations

import re
from collections import Counter
from typing import Iterable


def _normalize(text: str) -> list[str]:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return [t for t in text.split() if t]


def token_f1(prediction: str, reference: str) -> float:
    pred_tokens = _normalize(prediction)
    ref_tokens = _normalize(reference)
    if not pred_tokens or not ref_tokens:
        return 0.0

    pred_counter = Counter(pred_tokens)
    ref_counter = Counter(ref_tokens)
    common = sum((pred_counter & ref_counter).values())
    if common == 0:
        return 0.0

    precision = common / len(pred_tokens)
    recall = common / len(ref_tokens)
    return 2 * precision * recall / (precision + recall)


def exact_match(prediction: str, reference: str) -> float:
    return float(" ".join(_normalize(prediction)) == " ".join(_normalize(reference)))


def retrieval_hit(retrieved_sources: Iterable[str], expected_sources: Iterable[str]) -> float:
    retrieved_set = {s.strip().lower() for s in retrieved_sources}
    expected_set = {s.strip().lower() for s in expected_sources}
    return float(bool(retrieved_set.intersection(expected_set)))
