"""BM25-lite lexical scorer and hybrid score blender."""

from __future__ import annotations

import math
import re
from collections import Counter

from .chunker import Chunk

TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


class HybridRetriever:
    """Combines BM25-lite lexical relevance with Jaccard token overlap via alpha."""

    def __init__(self, chunks: list[Chunk], alpha: float = 0.65) -> None:
        if not 0.0 <= alpha <= 1.0:
            raise ValueError("alpha must be in [0, 1]")
        self.chunks = chunks
        self.alpha = alpha
        self._tokens = [tokenize(c.text) for c in chunks]
        self._df = Counter()
        for toks in self._tokens:
            for t in set(toks):
                self._df[t] += 1
        self._avg_len = (sum(len(t) for t in self._tokens) / len(self._tokens)) if self._tokens else 1.0

    def _bm25_score(self, q_tokens: list[str], idx: int, k1: float = 1.2, b: float = 0.75) -> float:
        doc_tokens = self._tokens[idx]
        tf = Counter(doc_tokens)
        n_docs = len(self.chunks)
        score = 0.0
        for t in q_tokens:
            if t not in tf:
                continue
            df = self._df[t]
            idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
            denom = tf[t] + k1 * (1.0 - b + b * len(doc_tokens) / self._avg_len)
            score += idf * (tf[t] * (k1 + 1.0)) / denom
        return score

    def _jaccard_score(self, q_tokens: list[str], idx: int) -> float:
        qs = set(q_tokens)
        ds = set(self._tokens[idx])
        if not qs or not ds:
            return 0.0
        return len(qs & ds) / len(qs | ds)

    def retrieve(self, query: str, top_k: int = 3) -> list[tuple[Chunk, float]]:
        q_tokens = tokenize(query)
        raw_bm25 = [self._bm25_score(q_tokens, i) for i in range(len(self.chunks))]
        max_bm25 = max(raw_bm25) if raw_bm25 else 0.0
        scored: list[tuple[Chunk, float]] = []
        for i, chunk in enumerate(self.chunks):
            norm_bm25 = (raw_bm25[i] / max_bm25) if max_bm25 > 0 else 0.0
            jacc = self._jaccard_score(q_tokens, i)
            blended = self.alpha * norm_bm25 + (1.0 - self.alpha) * jacc
            scored.append((chunk, round(blended, 4)))
        scored.sort(key=lambda pair: pair[1], reverse=True)
        return scored[:top_k]
