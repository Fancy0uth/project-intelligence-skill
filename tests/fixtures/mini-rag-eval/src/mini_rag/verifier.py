"""Citation verifier ensuring inline [chunk_id] citations belong to retrieved chunks."""

from __future__ import annotations

import re
from dataclasses import dataclass

from .chunker import Chunk

CITE_RE = re.compile(r"\[([A-Za-z0-9_#\-]+)\]")


@dataclass(frozen=True)
class CitationReport:
    cited_ids: list[str]
    valid_ids: list[str]
    unsupported_ids: list[str]
    all_supported: bool


def verify_citations(answer_text: str, retrieved_chunks: list[Chunk]) -> CitationReport:
    allowed = {c.chunk_id for c in retrieved_chunks}
    cited = CITE_RE.findall(answer_text)
    valid = [cid for cid in cited if cid in allowed]
    unsupported = [cid for cid in cited if cid not in allowed]
    return CitationReport(
        cited_ids=cited,
        valid_ids=valid,
        unsupported_ids=unsupported,
        all_supported=(len(cited) > 0 and len(unsupported) == 0),
    )
