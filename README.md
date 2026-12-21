# rag-gxp

A minimal RAG system over EU GMP Annex 11 (Computerised Systems, 2011) to learn how a RAG works after setting it up for work using Claude & Copilot Out-Of-the-Box features.

## Architecture

```
PDF
 └─ convert_and_chunk.py   → chunks.json        (Docling HybridChunker)
 └─ embed.py               → embeddings.json    (sentence-transformers)

Question
 └─ cosine_search.py       → top-3 chunks       (flat cosine similarity)
 └─ main.py                → answer + citations (Groq / Qwen)

Evaluation
 └─ eval/eval_set.csv      → 25 questions       (4 types)
 └─ scripts/eval.py        → eval_results.json
 └─ scripts/correctness_score.py → LLM-as-judge (0–10 per question)
```

## Stack

| Layer | Tool |
|---|---|
| PDF parsing | Docling `DocumentConverter` |
| Chunking | Docling `HybridChunker` (structure-aware) |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` (384-dim) |
| Vector search | Flat cosine similarity (numpy, 23 chunks) |
| Generation | Groq API — Qwen 3 |
| Evaluation | LLM-as-judge via Groq |

## Key lessons

- `HybridChunker` needs a `DoclingDocument`, not raw text. Converting PDF → markdown → chunker throws away the structure the chunker relies on. Convert once, chunk directly.
- **One file per vector does not scale.** Storing 23 `.npy` files is fragile and slow to load. A single `embeddings.json` with id + text + vector is cleaner and simpler to search.
- **HuggingFace hosted inference is unreliable for free.** HF's real value here is `sentence-transformers` for embeddings, not hosting generative LLMs. Use Groq for the generation step.
- **The embedding model does not answer.** It retrieves. The LLM answers. These are separate concerns with separate tools.
- **Temperature controls randomness, not speed.** `0.2` keeps answers consistent and factual — important for regulatory content.
- **LLM-as-judge needs a strict prompt.** Asking for a score without constraining the output format returns prose, not a number. `Reply with only a single integer between 0 and 10. No explanation.`

## Eval set

25 questions across 4 types: `single_clause`, `multi_clause`, `out_of_scope`, `paraphrase`. Out-of-scope questions (e.g. "Does Annex 11 require a specific RTO?") are the most important — a RAG that confidently answers questions the document doesn't answer is a compliance risk.
