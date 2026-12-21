import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
eval_path = ROOT / "eval" / "eval_results.json"


with open(eval_path, "r", encoding="utf-8") as f:
    eval_results = json.load(f)

# Calculate average score
total_score = 0

for entry in eval_results:
    score = entry.get("correctness_score")
    if score is not None:
        total_score += int(score)

average_score = total_score / len(eval_results) if eval_results else 0
print(f"Average Correctness Score: {average_score:.2f}")