from pathlib import Path
from typing import List, Dict


def load_legal_docs(path: str = "data/sample_legal_docs.txt") -> List[Dict]:
    """Load simple legal documents and split them into chunks.

    This is intentionally simple for a portfolio project:
    - Each [DOC ...] section becomes one retrievable chunk.
    - In a production legal RAG system, this would use citation-aware chunking,
      section headers, jurisdiction, date, and case metadata.
    """
    text = Path(path).read_text()
    raw_docs = [d.strip() for d in text.split("\n\n") if d.strip()]

    chunks = []
    for i, doc in enumerate(raw_docs, start=1):
        title = doc.split("\n")[0].replace("[", "").replace("]", "")
        body = "\n".join(doc.split("\n")[1:])
        chunks.append({
            "chunk_id": f"chunk_{i}",
            "title": title,
            "text": body,
            "citation": title
        })

    return chunks
