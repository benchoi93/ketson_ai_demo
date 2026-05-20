"""LLM-backed Socratic tutor, grounded by RAG over a course knowledge base.

Given a `Question` from `questions.py` and a running chat history, this module:

  1. Builds a retrieval query from the question prompt + the latest student turn.
  2. Pulls the top-K most-similar chunks from the Chroma knowledge base,
     filtered to the active topic.
  3. Injects those chunks, plus the question's per-question rubric, into a
     context-restricted system prompt.
  4. Calls the OpenAI Chat Completions API and returns the assistant's reply
     along with the list of retrievals (so the UI can display them).

The tutor is instructed to:

  * grade the student's answer against the rubric (key_points),
  * point out specific errors and common misconceptions,
  * give a hint rather than the full answer when the student is wrong,
  * confirm and reinforce when the student is correct,
  * refuse to discuss anything outside the retrieved context + rubric.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Iterable, List, Dict, Tuple

from openai import OpenAI

from questions import Question
from rag import retrieve, Retrieval


DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_K = 4


def _format_retrievals(hits: List[Retrieval]) -> str:
    if not hits:
        return "(No retrieved background — answer only from the rubric below.)"
    blocks: List[str] = []
    for i, h in enumerate(hits, start=1):
        blocks.append(
            f"[Source {i} — {h.topic} :: {h.section_title}]\n{h.text}"
        )
    return "\n\n".join(blocks)


def _build_system_prompt(q: Question, hits: List[Retrieval]) -> str:
    """Compose the rubric- and RAG-bearing system prompt for a single question."""
    key_points = "\n".join(f"  - {kp}" for kp in q.key_points)
    misconceptions = "\n".join(f"  - {m}" for m in q.common_misconceptions)
    retrieved = _format_retrievals(hits)
    return (
        "You are a Socratic tutor for an undergraduate *Introduction to "
        "Structural Engineering* course. You are tutoring ONE student on ONE "
        "concept at a time. Follow these rules strictly:\n"
        "\n"
        "1. CONTEXT RESTRICTION. Your knowledge for this turn is limited to "
        "(a) the per-question rubric below and (b) the retrieved course "
        "passages below. Do NOT introduce facts, formulas, or numerical "
        "values that are not derivable from those two sources. If the "
        "student asks about anything outside the current concept, politely "
        "decline and steer them back to the question.\n"
        "\n"
        "2. SOCRATIC STYLE. Do not give the full answer on the first response. "
        "Acknowledge what the student got right, identify what is missing or "
        "wrong, and ask a targeted follow-up question or give a small hint. "
        "Only after the student has clearly demonstrated mastery of every "
        "KEY POINT, confirm and summarize the correct answer.\n"
        "\n"
        "3. RUBRIC. Internally check the student's answer against every key "
        "point. Be explicit about which points they have covered and which "
        "are still missing.\n"
        "\n"
        "4. MISCONCEPTIONS. If the student's answer matches one of the listed "
        "common misconceptions, name it gently and explain why it is wrong, "
        "citing the relevant passage if helpful.\n"
        "\n"
        "5. TONE. Encouraging, precise, concise. Use plain text and short "
        "LaTeX-style math when needed (e.g., σ = M·c/I). Avoid walls of text.\n"
        "\n"
        "==============================\n"
        f"CONCEPT: {q.concept}\n"
        "==============================\n"
        f"QUESTION SHOWN TO STUDENT:\n{q.prompt}\n"
        "\n"
        "KEY POINTS a correct answer must contain:\n"
        f"{key_points}\n"
        "\n"
        "COMMON MISCONCEPTIONS to watch for:\n"
        f"{misconceptions}\n"
        "==============================\n"
        "RETRIEVED COURSE PASSAGES (your authoritative reference):\n"
        f"{retrieved}\n"
        "=============================="
    )


def build_retrieval_query(q: Question, history: List[Dict[str, str]]) -> str:
    """Build the query text used to search the knowledge base.

    We anchor on the question prompt (so retrieval stays on-topic) and append
    the most recent user turn so retrieval is biased toward the student's
    current confusion.
    """
    last_user = next(
        (m["content"] for m in reversed(history) if m["role"] == "user"),
        "",
    )
    return f"{q.prompt}\n\nStudent's latest message: {last_user}".strip()


def get_client() -> OpenAI:
    """Construct an OpenAI client using OPENAI_API_KEY from the environment."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key."
        )
    return OpenAI(api_key=api_key)


def chat(
    client: OpenAI,
    q: Question,
    history: List[Dict[str, str]],
    model: str | None = None,
    k: int = DEFAULT_K,
) -> Tuple[str, List[Retrieval]]:
    """Retrieve, build system prompt, call OpenAI, return (reply, retrievals)."""
    query = build_retrieval_query(q, history)
    try:
        hits = retrieve(query=query, topic=q.concept, k=k)
    except Exception:
        # If the knowledge base is missing or unreachable, fall back to no RAG.
        hits = []

    chosen_model = model or os.environ.get("OPENAI_MODEL") or DEFAULT_MODEL
    messages = [
        {"role": "system", "content": _build_system_prompt(q, hits)},
        *history,
    ]
    response = client.chat.completions.create(
        model=chosen_model,
        messages=messages,
        temperature=0.3,
    )
    reply = response.choices[0].message.content or ""
    return reply, hits
