from groq import Groq
from dotenv import load_dotenv
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent / "scripts"))

from scripts.cosine_search import cosine_search

load_dotenv()

client = Groq()

SYSTEM_PROMPT = """You are a GxP regulatory assistant specialised in EU GMP Annex 11.
Answer only based on the context chunks provided.
If the answer is not in the context, say "I cannot find this in the provided document."
Always cite the chunk number(s) you used, e.g. [Chunk 1]."""


def build_context_question(chunks, question):
    context = "\n\n".join(
        f"[Chunk {i+1}] {chunk['text']}" for i, chunk in enumerate(chunks)
    )
    return f"Context:\n\n{context}\n\nQuestion: {question}"


def ask(question):
    top_k_chunks = cosine_search(question)
    prompt = build_context_question(top_k_chunks, question)

    completion = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2, # randomness, here it's low to have something more consistent
        max_completion_tokens=2048,
    )
    return completion.choices[0].message.content
    

if __name__ == "__main__":
    question = "What are the data storage requirements?"
    answer = ask(question)
    print(answer)
