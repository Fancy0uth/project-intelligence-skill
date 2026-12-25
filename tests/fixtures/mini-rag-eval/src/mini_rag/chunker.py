"""Fixed-size word chunker with configurable overlap."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_id: str
    text: str


def chunk_document(doc_id: str, text: str, chunk_words: int = 80, overlap_words: int = 16) -> list[Chunk]:
    if chunk_words <= 0:
        raise ValueError("chunk_words must be > 0")
    if overlap_words < 0 or overlap_words >= chunk_words:
        raise ValueError("overlap_words must satisfy 0 <= overlap < chunk_words")
    words = text.split()
    if not words:
        return []
    step = chunk_words - overlap_words
    chunks: list[Chunk] = []
    idx = 0
    for start in range(0, len(words), step):
        piece = " ".join(words[start : start + chunk_words])
        idx += 1
        chunks.append(Chunk(chunk_id=f"{doc_id}#C{idx}", doc_id=doc_id, text=piece))
        if start + chunk_words >= len(words):
            break
    return chunks
