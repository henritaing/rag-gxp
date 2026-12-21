from pathlib import Path
import csv
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
sys.path.append(str(ROOT / "scripts"))

from main import ask
from cosine_search import cosine_search

eval_path = ROOT / "eval" / "eval_set.csv"

with open(eval_path, "r", encoding="utf-8") as f:
    eval_set = list(csv.DictReader(f))

for entry in eval_set:
    question = entry["question"]

    chunks = cosine_search(question)
    entry["retrieved_sections"] = [chunk["text"][:100] for chunk in chunks]

    actual_answer = ask(question)
    entry["actual_answer"] = actual_answer

with open(ROOT / "eval" / "eval_results.json", "w", encoding="utf-8") as f:
    json.dump(eval_set, f, ensure_ascii=False, indent=2)
