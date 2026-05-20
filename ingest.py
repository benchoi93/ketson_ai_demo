"""Ingest the markdown knowledge corpus into a persistent ChromaDB collection.

Usage:

    python ingest.py           # ingest only new files
    python ingest.py --rebuild # wipe the collection and re-ingest everything

The corpus lives in ./knowledge/*.md. Each file carries a small YAML-style
frontmatter block at the top:

    ---
    topic: Static Equilibrium
    source: Course reference notes ...
    ---

The file body is split into chunks at H2 (`## `) headings. Any section longer
than MAX_WORDS_PER_CHUNK is split further on paragraph boundaries so that no
single chunk dominates a retrieval.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, List, Tuple

import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from dotenv import load_dotenv


load_dotenv()


# --- Configuration -----------------------------------------------------------

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"
CHROMA_DIR = Path(__file__).parent / "chroma_db"
COLLECTION_NAME = "course_kb"
EMBED_MODEL = "text-embedding-3-small"
MAX_WORDS_PER_CHUNK = 700


# --- Frontmatter parsing -----------------------------------------------------

def _parse_frontmatter(text: str) -> Tuple[dict, str]:
    """Return (metadata, body) by parsing a leading `---\\n...\\n---\\n` block."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    block = text[3:end].strip()
    body = text[end + 4 :].lstrip("\n")
    meta: dict = {}
    for line in block.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, body


# --- Chunking ----------------------------------------------------------------

@dataclass
class Chunk:
    text: str
    metadata: dict
    chunk_id: str


def _split_section_if_long(title: str, body: str) -> List[str]:
    """Split a section into <= MAX_WORDS_PER_CHUNK-word pieces on blank lines."""
    words = body.split()
    if len(words) <= MAX_WORDS_PER_CHUNK:
        return [body.strip()]
    pieces: List[str] = []
    buf: List[str] = []
    count = 0
    for para in body.split("\n\n"):
        para_words = len(para.split())
        if count + para_words > MAX_WORDS_PER_CHUNK and buf:
            pieces.append("\n\n".join(buf).strip())
            buf, count = [], 0
        buf.append(para)
        count += para_words
    if buf:
        pieces.append("\n\n".join(buf).strip())
    return pieces


def _chunks_for_file(path: Path) -> Iterator[Chunk]:
    raw = path.read_text(encoding="utf-8")
    meta, body = _parse_frontmatter(raw)
    topic = meta.get("topic", path.stem)
    source = meta.get("source", path.name)

    # Split on top-level `## ` headings. A file may have a preamble before the
    # first heading; treat it as its own "Overview" section.
    parts = body.split("\n## ")
    sections: List[Tuple[str, str]] = []
    if parts[0].strip():
        sections.append(("Overview", parts[0].strip()))
    for part in parts[1:]:
        header, _, rest = part.partition("\n")
        sections.append((header.strip(), rest.strip()))

    for sec_idx, (title, body_text) in enumerate(sections):
        for piece_idx, piece in enumerate(_split_section_if_long(title, body_text)):
            # Prepend the section title so the embedding sees the topical hint.
            text = f"## {title}\n\n{piece}"
            chunk_id = hashlib.sha1(
                f"{path.name}|{sec_idx}|{piece_idx}|{piece[:64]}".encode("utf-8")
            ).hexdigest()
            yield Chunk(
                text=text,
                metadata={
                    "topic": topic,
                    "source": source,
                    "file": path.name,
                    "section_title": title,
                    "section_idx": sec_idx,
                    "piece_idx": piece_idx,
                },
                chunk_id=chunk_id,
            )


# --- Chroma plumbing ---------------------------------------------------------

def _get_collection(rebuild: bool):
    if not os.environ.get("OPENAI_API_KEY"):
        print(
            "ERROR: OPENAI_API_KEY is not set. Copy .env.example to .env and add your key.",
            file=sys.stderr,
        )
        sys.exit(1)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    ef = OpenAIEmbeddingFunction(
        api_key=os.environ["OPENAI_API_KEY"],
        model_name=EMBED_MODEL,
    )
    if rebuild:
        try:
            client.delete_collection(COLLECTION_NAME)
            print(f"Deleted existing collection '{COLLECTION_NAME}'.")
        except Exception:
            pass
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"description": "Structural engineering course knowledge base"},
    )


def ingest(rebuild: bool = False) -> int:
    """Ingest every .md file under knowledge/. Returns the number of chunks added."""
    files = sorted(KNOWLEDGE_DIR.glob("*.md"))
    if not files:
        print(f"No .md files found in {KNOWLEDGE_DIR}", file=sys.stderr)
        return 0

    collection = _get_collection(rebuild=rebuild)
    existing_ids = set(collection.get(include=[])["ids"])

    added = 0
    for path in files:
        chunks = list(_chunks_for_file(path))
        new_chunks = [c for c in chunks if c.chunk_id not in existing_ids]
        if not new_chunks:
            print(f"  {path.name}: already indexed ({len(chunks)} chunks)")
            continue
        collection.add(
            documents=[c.text for c in new_chunks],
            metadatas=[c.metadata for c in new_chunks],
            ids=[c.chunk_id for c in new_chunks],
        )
        added += len(new_chunks)
        print(f"  {path.name}: indexed {len(new_chunks)} new chunks (total {len(chunks)})")

    print(f"Done. Added {added} chunks. Collection now holds {collection.count()} chunks.")
    return added


def collection_is_populated() -> bool:
    """Check whether the persisted Chroma collection already has any chunks."""
    if not CHROMA_DIR.exists():
        return False
    try:
        client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        col = client.get_collection(COLLECTION_NAME)
        return col.count() > 0
    except Exception:
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Delete the existing collection and re-ingest everything.",
    )
    args = parser.parse_args()
    ingest(rebuild=args.rebuild)


if __name__ == "__main__":
    main()
