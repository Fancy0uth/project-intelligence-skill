"""Unit tests for mini-rag-eval."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from mini_rag.chunker import chunk_document
from mini_rag.retriever import HybridRetriever
from mini_rag.verifier import verify_citations


class TestMiniRagEval(unittest.TestCase):
    def test_chunk_retrieve_and_verify_citations(self):
        chunks = chunk_document("doc1", "hybrid retrieval blends bm25 lexical scoring with token overlap", chunk_words=6, overlap_words=2)
        self.assertGreaterEqual(len(chunks), 2)
        retriever = HybridRetriever(chunks, alpha=0.65)
        top = retriever.retrieve("bm25 lexical scoring", top_k=2)
        self.assertEqual(len(top), 2)
        top_chunks = [c for c, _ in top]

        ok_rep = verify_citations(f"Hybrid scoring uses BM25 [{top_chunks[0].chunk_id}].", top_chunks)
        self.assertTrue(ok_rep.all_supported)

        bad_rep = verify_citations("Unsupported claim [doc99#C9].", top_chunks)
        self.assertFalse(bad_rep.all_supported)
        self.assertEqual(bad_rep.unsupported_ids, ["doc99#C9"])


if __name__ == "__main__":
    unittest.main()
