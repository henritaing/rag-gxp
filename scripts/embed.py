from sentence_transformers import SentenceTransformer
from pathlib import Path
import json

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

ROOT = Path(__file__).resolve().parents[1]
source_chunks = ROOT / "processed" / "chunks.json"

with open(source_chunks, "r", encoding="utf-8") as f:
    chunks = json.load(f)

embeddings = [model.encode(chunk["text"]) for chunk in chunks]

with open(ROOT / "processed" / "embeddings.json", "w", encoding="utf-8") as f:
    json.dump([{"id": i, "embedding": embedding.tolist(), "text": chunks[i]["text"]} 
               for i, embedding in enumerate(embeddings)], 
               f, ensure_ascii=False, indent=2)
