from pathlib import Path
import json
from docling.chunking import HybridChunker
from docling.document_converter import DocumentConverter

ROOT = Path(__file__).resolve().parents[1]
source_pdf = ROOT / "source" / "annex11_01-2011_en_0.pdf"

doc = DocumentConverter().convert(source_pdf).document # convert


chunker = HybridChunker() # chunker
chunks = list(chunker.chunk(doc))

records = [
    {"id": i, "text": chunker.contextualize(chunk=chunk)}
    for i, chunk in enumerate(chunks)
]

with open(ROOT / "processed" / "chunks.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)


