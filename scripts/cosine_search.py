from pathlib import Path
import json
import numpy as np
from sentence_transformers import SentenceTransformer

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


ROOT = Path(__file__).resolve().parents[1]

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

with open(ROOT / "processed" / "embeddings.json", "r", encoding="utf-8") as f:
    embeddings = json.load(f)


def embed_query(query: str):
    """
    Embed a query using the same model used for chunk embeddings.
    """
    return model.encode(query)


def cosine_search(query: str):
    """
    Search for a query in the processed chunks and return the matching chunks.
    """

    query_embedding = embed_query(query)

    scores = []

    for embedding in embeddings:
        score = cosine_similarity(np.array(embedding["embedding"]), query_embedding)
        embedding["score"] = score
        scores.append(score)

    top_k = np.argsort(scores)[::-1][:3]  # indices of top 3 chunks

    return [embeddings[i] for i in top_k]