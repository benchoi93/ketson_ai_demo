# Ketson — Structural Engineering Socratic Tutor

LLM-based course-instruction chatbot. The tutor presents one concept question
at a time, grades the student's answer against a rubric, asks Socratic
follow-ups, and grounds every response in a course-specific knowledge base
retrieved via RAG. Built for an *Introduction to Structural Engineering*
class but the architecture generalizes to any rubric + corpus pair.

## Stack

- **UI**: Streamlit (single-file `app.py`, `st.chat_*` primitives)
- **LLM**: OpenAI Chat Completions (default `gpt-4o-mini`, overridable via `OPENAI_MODEL`)
- **Embeddings**: OpenAI `text-embedding-3-small`
- **Vector DB**: ChromaDB, embedded persistent client at `./chroma_db/`
- **Config**: `.env` (see `.env.example`), loaded via `python-dotenv`

## Module layout

```
app.py          Streamlit UI. Sidebar concept picker, chat panel,
                "Retrieved context (last turn)" expander for transparency.
                Auto-runs ingestion if the Chroma collection is empty.

tutor.py        OpenAI chat wrapper. Builds the retrieval query, calls
                rag.retrieve(), composes a rubric+RAG system prompt, and
                returns (reply, retrievals).

rag.py          Thin Chroma query interface. retrieve(query, topic, k)
                returns List[Retrieval]. Caches the client at module level.

ingest.py       CLI ingestion: reads knowledge/*.md, parses frontmatter,
                splits on H2 headings (long sections subdivided on blank
                lines), embeds via OpenAI, persists to chroma_db/.
                Idempotent; --rebuild wipes and re-ingests.

questions.py    Question bank. Each Question has concept, prompt, context,
                key_points (grading rubric), common_misconceptions.
                The `concept` field is also the Chroma metadata topic key.

knowledge/      Reference corpus, one .md file per topic with YAML
                frontmatter. ~600-800 words/file, structured with ## sections.
                Currently 9 topics, 58 chunks indexed.

chroma_db/      Persisted Chroma collection (gitignored). Built on first run.
```

## How to run

```bash
# One-time setup
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env   # then add your OPENAI_API_KEY

# Build the knowledge index (auto-runs on first Streamlit launch too)
.venv/bin/python ingest.py

# Launch
.venv/bin/streamlit run app.py
# → http://localhost:8501
```

After editing any file in `knowledge/`: `python ingest.py --rebuild`.

## Data flow per chat turn

1. User submits a message via `st.chat_input`.
2. `app.py` appends it to `st.session_state.messages` and calls `tutor.chat(...)`.
3. `tutor.build_retrieval_query()` anchors on the question prompt and adds the
   latest user turn → embeds it via the same OpenAI model.
4. `rag.retrieve(topic=Question.concept, k=4)` returns the top-K chunks
   filtered to the active topic.
5. `tutor._build_system_prompt()` injects: the rubric (`key_points`,
   `common_misconceptions`) + the retrieved chunks + Socratic-style rules.
6. OpenAI chat completion returns the reply; retrievals are exposed in the
   sidebar so the student/instructor can see the grounding.

## Conventions

- All academic-style writing in the knowledge corpus uses plain Markdown
  with inline math (e.g., `σ = M·c/I`) — no LaTeX environments. The model
  echoes that style.
- Per-question rubric (`key_points`, `common_misconceptions`) stays in
  `questions.py`. General reference material goes in `knowledge/`. Don't
  conflate the two.
- Chunk IDs are SHA-1 of `(filename, section_idx, piece_idx, first 64 chars)`.
  Stable across reruns, so re-ingestion is idempotent without `--rebuild`.

## Extending

- **Add a topic**: write `knowledge/NN_topic_name.md` with frontmatter
  `topic: <name>`, add a matching `Question(concept="<name>", ...)` in
  `questions.py`, then `python ingest.py`.
- **Swap the chat model**: set `OPENAI_MODEL=gpt-4o` (or similar) in `.env`.
- **Swap the embedding model**: change `EMBED_MODEL` in both `ingest.py` and
  `rag.py`, then `python ingest.py --rebuild`.
- **Cross-topic retrieval**: pass `topic=None` to `rag.retrieve()` to search
  the whole corpus (currently locked per-question for focus).

## Original brief (preserved for reference)

> Design a LLM-based chatbot for course instruction. The idea is to give a
> student a question that includes some description of a concept; the student
> answers and the AI corrects things if necessary. Content should be
> restricted to the given context. Create sample questions for an intro to
> structural engineering class. Use Streamlit; use OpenAI API with keys
> provided in `.env`.
