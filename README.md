# AI Document Assistant — Backend

Production-ready AI Document Assistant (RAG) backend, built as part of
the **AI Engineering Bootcamp** series. This codebase doubles as a
reusable **AI engineering template** — the same layered structure is
meant to be copied for future projects (research agents, resume
analyzers, etc.) so the architecture, config, logging, and testing
setup stay consistent across the whole series.

> Episode 1 scope only: architecture, configuration, and a verified
> health endpoint. No embedding, chunking, or LLM logic yet — that
> starts in Episode 2. Most folders below are intentionally empty
> placeholders that outline where future code will live.

## Stack

- **FastAPI** + **Uvicorn** — API layer
- **Pydantic Settings** — strict environment variable validation
- **LangChain** (`langchain-core`, `langchain-huggingface`, `langchain-ollama`) — orchestration (wired up in later episodes)
- **ChromaDB** — local vector database (wired up in Episode 3)
- **PyMuPDF** — PDF text extraction (wired up in Episode 2)
- **pytest** — testing

## Architecture

Requests flow through distinct layers, each with one job:

```
API  ->  Service  ->  Repository  ->  Storage
```

- **`api/`** — HTTP boundary only: routes, request/response wiring.
- **`services/`** — business logic / use cases.
- **`repositories/`** — abstracts *how* data is fetched/stored behind an interface.
- **`storage/`** — concrete implementations (ChromaDB, Postgres, Redis, S3) the repositories talk to.
- **`domain/`** — core entities and rules, independent of any framework.
- **`models/`** — persistence models (e.g. ORM), distinct from `schemas/` which are API contracts.
- **`clients/`** — thin wrappers around external SDKs (Ollama, HuggingFace, OpenAI) so vendor calls live in one place.
- **`rag/`** — the RAG pipeline, split by responsibility (`loader`, `splitter`, `embedder`, `retriever`, `generator`, `pipeline`).

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   ├── endpoints/       # individual route modules
│   │   │   └── router.py        # aggregates v1 routes
│   │   └── deps.py              # shared FastAPI dependencies
│   ├── config/
│   │   ├── settings.py          # Pydantic Settings (env-sourced)
│   │   ├── logging.py           # logging setup
│   │   └── constants.py         # fixed, non-env constants
│   ├── domain/                   # core business entities (empty until needed)
│   ├── models/                   # persistence models (empty until needed)
│   ├── schemas/                  # Pydantic request/response models
│   ├── repositories/              # data-access interfaces (empty until Ep. 2+)
│   ├── storage/
│   │   ├── vector_db/            # ChromaDB integration (Ep. 3)
│   │   ├── postgres/              # relational store, if/when needed
│   │   ├── redis/                 # cache/session store, if/when needed
│   │   └── s3/                    # object storage, if/when needed
│   ├── services/                  # business logic (empty until Ep. 2+)
│   ├── clients/                   # SDK wrappers: ollama, huggingface, openai
│   ├── rag/
│   │   ├── loader/                # PDF text extraction (PyMuPDF)
│   │   ├── splitter/               # chunking strategies
│   │   ├── embedder/               # embedding generation (HuggingFace)
│   │   ├── retriever/              # similarity search
│   │   ├── generator/              # prompt + LLM call (Ollama)
│   │   └── pipeline/               # orchestrates the RAG flow
│   ├── prompt_templates/          # externalized prompts, not hardcoded
│   │   ├── system_prompt.txt
│   │   ├── rag_prompt.txt
│   │   └── chat_prompt.txt
│   ├── utils/                     # shared helpers
│   ├── uploads/                    # uploaded PDF storage
│   └── main.py                     # FastAPI app factory / entrypoint
├── scripts/
│   ├── download_models.py         # pull required Ollama models
│   ├── reset_db.py                # wipe local vector store
│   ├── seed_database.py           # seed sample docs (Ep. 3+)
│   └── create_embeddings.py       # batch-embed documents (Ep. 3+)
├── tests/
│   ├── unit/
│   ├── integration/
│   └── api/
│       └── test_health.py
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

```bash
cd backend
python3.12 -m venv .venv   # tokenizers/PyO3 doesn't yet support 3.14 — use 3.12 or 3.11
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env       # then edit values as needed
```

## Run

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.
Interactive docs: `http://localhost:8000/docs`

## Verify

```bash
curl http://localhost:8000/api/v1/health
```

Expected response:

```json
{
  "status": "ok",
  "app_name": "AI Document Assistant",
  "version": "0.1.0",
  "environment": "development",
  "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
  "llm_model": "phi4",
  "vector_db": "chromadb"
}
```

## Test

```bash
pytest
```

## Roadmap

| Episode | Focus |
|---|---|
| 1 | Architecture, config, health check *(this repo state)* |
| 2 | PDF upload + text extraction (PyMuPDF) + chunking |
| 3 | Embeddings (HuggingFace) + ChromaDB integration |
| 4 | RAG pipeline: prompt templates, Ollama LLM, citations |
| 5 | React + TailwindCSS frontend |
| 6 | Docker / Docker Compose deployment |
