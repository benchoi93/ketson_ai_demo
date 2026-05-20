"""Streamlit UI for the structural-engineering Socratic tutor (RAG-grounded).

Run with:

    streamlit run app.py
"""

from __future__ import annotations

import os

import streamlit as st
from dotenv import load_dotenv

from questions import QUESTIONS, get_question, list_concepts
from tutor import chat, get_client
import ingest as ingest_mod
import rag


load_dotenv()


st.set_page_config(
    page_title="Structural Engineering Tutor",
    page_icon=":construction:",
    layout="centered",
)


# --- One-time setup: ensure the knowledge base is built ---------------------

@st.cache_resource(show_spinner=False)
def _ensure_kb_built() -> int:
    """Build the Chroma collection on first launch if it is empty.

    Returns the number of chunks present after this call. Cached so this only
    runs once per Streamlit process — subsequent re-runs of the script reuse
    the same persisted collection.
    """
    if ingest_mod.collection_is_populated():
        return _safe_count()
    if not os.environ.get("OPENAI_API_KEY"):
        return 0
    with st.spinner("Building knowledge base for the first time (embedding 9 topics)..."):
        ingest_mod.ingest(rebuild=False)
    return _safe_count()


def _safe_count() -> int:
    try:
        return rag._get_collection().count()  # noqa: SLF001 — read-only count
    except Exception:
        return 0


def _reset_chat(concept: str) -> None:
    """Reset the conversation when the active concept changes (or on demand)."""
    st.session_state.active_concept = concept
    st.session_state.last_retrievals = []
    q = get_question(concept)
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                f"**Topic: {q.concept}**\n\n{q.prompt}\n\n"
                "_Type your answer below. I'll point out anything missing or "
                "incorrect and ask follow-up questions until you've covered "
                "every key idea._"
            ),
        }
    ]


# --- Sidebar -----------------------------------------------------------------

st.sidebar.title("Course Tutor")
st.sidebar.caption("Intro to Structural Engineering")

concepts = list_concepts()
selected = st.sidebar.selectbox(
    "Choose a concept",
    concepts,
    index=0,
    help="Each concept is a self-contained Socratic question grounded by RAG.",
)

if st.sidebar.button("Reset conversation"):
    _reset_chat(selected)

st.sidebar.markdown("---")
st.sidebar.markdown(
    "**How it works**\n\n"
    "1. Pick a concept on the left.\n"
    "2. Read the question shown at the top of the chat.\n"
    "3. Type your best answer.\n"
    "4. The tutor grades your answer against a rubric and pulls in the "
    "relevant passages from the course knowledge base before responding."
)

model_in_use = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
st.sidebar.caption(f"Chat model: `{model_in_use}`  ·  Embeddings: `text-embedding-3-small`")


# --- API key check -----------------------------------------------------------

if not os.environ.get("OPENAI_API_KEY"):
    st.error(
        "**`OPENAI_API_KEY` is not set.**\n\n"
        "Copy `.env.example` to `.env` and fill in your OpenAI API key, then "
        "restart the app:\n\n"
        "```bash\ncp .env.example .env\n# then edit .env\n```"
    )
    st.stop()


# --- Knowledge-base readiness ------------------------------------------------

n_chunks = _ensure_kb_built()
if n_chunks == 0:
    st.error(
        "Knowledge base is empty. Run `python ingest.py` from a terminal "
        "(with .env configured) to build the Chroma index, then refresh."
    )
    st.stop()
else:
    st.sidebar.caption(f"Knowledge base: **{n_chunks} chunks** indexed")


# --- Session state initialization -------------------------------------------

if "active_concept" not in st.session_state:
    _reset_chat(selected)

# If the user switches topics in the sidebar, refresh the chat.
if st.session_state.active_concept != selected:
    _reset_chat(selected)


# --- Main chat panel ---------------------------------------------------------

q = get_question(st.session_state.active_concept)
st.title("Structural Engineering Tutor")
st.caption(f"Currently tutoring: **{q.concept}**")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Your answer or follow-up question...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Retrieving context and thinking..."):
            try:
                client = get_client()
                history_for_api = st.session_state.messages[1:]
                reply, hits = chat(client, q, history_for_api)
                st.session_state.last_retrievals = hits
            except Exception as e:  # noqa: BLE001 — surface any API error in UI
                reply = f":warning: Error contacting the model: `{e}`"
                st.session_state.last_retrievals = []
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})


# --- Retrieval-debug panel ---------------------------------------------------

if st.session_state.get("last_retrievals"):
    with st.sidebar.expander("Retrieved context (last turn)", expanded=False):
        for i, h in enumerate(st.session_state.last_retrievals, start=1):
            st.markdown(
                f"**{i}. {h.section_title}**  \n"
                f"_{h.topic} · distance {h.distance:.3f}_"
            )
            preview = h.text[:300].replace("\n", " ")
            st.caption(preview + ("..." if len(h.text) > 300 else ""))
