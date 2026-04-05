from __future__ import annotations

import argparse
import csv
import statistics
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from rag_app.config import AppConfig
from rag_app.evaluation import exact_match, retrieval_hit, token_f1
from rag_app.pipeline import RAGPipeline
from rag_app.utils import load_jsonl, now_timestamp


def run_config(config_path: str, qa_rows: list[dict], chunk_size: int) -> tuple[list[dict], dict]:
    config = AppConfig.from_yaml(config_path)
    pipe = RAGPipeline(config=config, chunk_size=chunk_size)

    rows: list[dict] = []
    for item in qa_rows:
        question = item["question"]
        gold_answer = item["answer"]
        gold_sources = item.get("sources", [])

        pred = pipe.answer(question)

        em = exact_match(pred["answer"], gold_answer)
        f1 = token_f1(pred["answer"], gold_answer)
        hit = retrieval_hit(pred["sources"], gold_sources)

        rows.append(
            {
                "system_name": config.system_name,
                "config_path": config_path,
                "chunk_size": chunk_size,
                "question": question,
                "gold_answer": gold_answer,
                "pred_answer": pred["answer"],
                "sources": " | ".join(pred["sources"]),
                "exact_match": em,
                "token_f1": f1,
                "retrieval_hit": hit,
            }
        )

    summary = {
        "system_name": config.system_name,
        "config_path": config_path,
        "chunk_size": chunk_size,
        "exact_match_avg": statistics.mean([r["exact_match"] for r in rows]) if rows else 0.0,
        "token_f1_avg": statistics.mean([r["token_f1"] for r in rows]) if rows else 0.0,
        "retrieval_hit_avg": statistics.mean([r["retrieval_hit"] for r in rows]) if rows else 0.0,
        "n_questions": len(rows),
    }

    return rows, summary


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_markdown(path: Path, summaries: list[dict]) -> None:
    lines = [
        "# RAG Experiment Summary",
        "",
        "| System | Config | Chunk Size | EM | Token F1 | Retrieval Hit | N |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for s in summaries:
        lines.append(
            f"| {s['system_name']} | {s['config_path']} | {s['chunk_size']} | "
            f"{s['exact_match_avg']:.3f} | {s['token_f1_avg']:.3f} | {s['retrieval_hit_avg']:.3f} | {s['n_questions']} |"
        )

    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run RAG comparative experiments.")
    parser.add_argument("--configs", nargs="+", required=True, help="List of config YAML files")
    parser.add_argument("--qa-file", required=True, help="Path to eval QA JSONL")
    parser.add_argument("--chunk-sizes", nargs="+", required=True, type=int, help="Chunk sizes to evaluate")
    args = parser.parse_args()

    load_dotenv()
    qa_rows = load_jsonl(args.qa_file)
    if not qa_rows:
        raise ValueError(f"No QA rows found in {args.qa_file}")

    all_rows: list[dict] = []
    summaries: list[dict] = []

    for cfg in args.configs:
        for chunk_size in args.chunk_sizes:
            print(f"Running config={cfg} chunk_size={chunk_size} ...")
            rows, summary = run_config(cfg, qa_rows, chunk_size)
            all_rows.extend(rows)
            summaries.append(summary)

    out_dir = ROOT / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = now_timestamp()

    details_csv = out_dir / f"experiment_details_{stamp}.csv"
    summary_csv = out_dir / f"experiment_summary_{stamp}.csv"
    summary_md = out_dir / f"experiment_summary_{stamp}.md"

    write_csv(details_csv, all_rows)
    write_csv(summary_csv, summaries)
    write_markdown(summary_md, summaries)

    print(f"Saved details: {details_csv}")
    print(f"Saved summary: {summary_csv}")
    print(f"Saved markdown: {summary_md}")


if __name__ == "__main__":
    main()
