
from groq import Groq
from dotenv import load_dotenv
from pathlib import Path
import json

load_dotenv()

client = Groq()

SYSTEM_PROMPT = """You are an evaluator assessing the correctness of answers to GxP regulatory questions.
Compare the expected answer and the actual answer.
Reply with only a single integer between 0 and 10. No explanation."""

ROOT = Path(__file__).resolve().parents[1]
eval_path = ROOT / "eval" / "eval_results.json"

with open(eval_path, "r", encoding="utf-8") as f:
    eval_results = json.load(f)


for entry in eval_results:
    entry_id = entry["id"]
    expected_answer = entry["expected_answer"]
    actual_answer = entry["actual_answer"]

    # Create a prompt for the LLM to evaluate the correctness
    prompt = f"Expected Answer: {expected_answer}\n\nActual Answer: {actual_answer}"

    completion = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_completion_tokens=2048,
    )

    # Extract the correctness score from the LLM's response
    correctness_score = completion.choices[0].message.content

    # Update the entry with the correctness score
    entry["correctness_score"] = correctness_score

with open(ROOT / "eval" / "eval_results.json", "w", encoding="utf-8") as f:
    json.dump(eval_results, f, ensure_ascii=False, indent=2)