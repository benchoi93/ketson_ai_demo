"""Retrieval interface over the Chroma course-knowledge collection.

Typical usage:

    from rag import retrieve
    hits = retrieve(topic="Beam Deflection", query="What does L^4 mean here?", k=4)
    for h in hits:
        print(h.section_title, h.distance, h.text[:80])

A single Chroma client + collection is cached at the module level, so import
cost is paid once.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from dotenv import load_dotenv


load_dotenv()

CHROMA_DIR = Path(__file__).parent / "chroma_db"
COLLECTION_NAME = "course_kb"
EMBED_MODEL = "text-embedding-3-small"


@dataclass
class Retrieval:
    """One retrieved chunk plus its metadata and similarity score."""
    text: str
    topic: str
    section_title: str
    source: str
    distance: float


_collection = None  # module-level singleton; populated on first call


def _get_collection():
    global _collection
    if _collection is not None:
        return _collection
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key."
        )
    if not CHROMA_DIR.exists():
        raise RuntimeError(
            f"Chroma database directory not found at {CHROMA_DIR}. "
            "Run `python ingest.py` first to build the knowledge index."
        )
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    ef = OpenAIEmbeddingFunction(
        api_key=os.environ["OPENAI_API_KEY"],
        model_name=EMBED_MODEL,
    )
    _collection = client.get_collection(COLLECTION_NAME, embedding_function=ef)
    return _collection


def retrieve(
    query: str,
    topic: Optional[str] = None,
    k: int = 4,
) -> List[Retrieval]:
    """Return the top-k chunks most similar to `query`.

    If `topic` is provided, retrieval is restricted to chunks whose metadata
    `topic` field matches exactly. Otherwise the search spans every topic.
    """
    collection = _get_collection()
    where = {"topic": topic} if topic else None
    result = collection.query(
        query_texts=[query],
        n_results=k,
        where=where,
        include=["documents", "metadatas", "distances"],
    )

    hits: List[Retrieval] = []
    docs = result["documents"][0] if result["documents"] else []
    metas = result["metadatas"][0] if result["metadatas"] else []
    dists = result["distances"][0] if result["distances"] else []
    for text, meta, dist in zip(docs, metas, dists):
        hits.append(
            Retrieval(
                text=text,
                topic=str(meta.get("topic", "")),
                section_title=str(meta.get("section_title", "")),
                source=str(meta.get("source", "")),
                distance=float(dist),
            )
        )
    return hits


def is_ready() -> bool:
    """Return True if the Chroma collection exists and has at least one chunk."""
    try:
        col = _get_collection()
        return col.count() > 0
    except Exception:
        return False
