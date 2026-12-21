from pathlib import Path
import shutil
from docling.document_converter import DocumentConverter

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "source" / "annex11_01-2011_en_0.pdf"

target_dir = ROOT / "processed"

copied = Path(shutil.copy(source, target_dir)) 

doc = DocumentConverter().convert(copied).document

processed_file = target_dir / f"{copied}.md"

with open(processed_file, "w", encoding="utf-8") as f:
    f.write(doc.export_to_markdown())
    
