# AI Research Synthesis — RAG with Database Knowledge Base

A Retrieval-Augmented Generation (RAG) system that stores a curated knowledge base in a **SQLite database**, embeds the content into **ChromaDB**, and answers questions about Agentic AI using **GPT-4o-mini**.

## Architecture

```
┌─────────────────┐     ┌──────────────┐     ┌──────────────┐     ┌─────────────┐
│  .txt documents │────▶│   SQLite DB  │────▶│   ChromaDB   │────▶│  RAG Q&A    │
│ (knowledge_base)│     │ (storage)    │     │ (vectors)    │     │ (LLM)       │
└─────────────────┘     └──────────────┘     └──────────────┘     └─────────────┘
     Step 1                Step 1               Step 2              Steps 3 & 4
```

### Project Structure

```
├── research_rag/              # Core package
│   ├── settings.py            # Paths, model names, hyperparameters
│   ├── config.py              # API key loading
│   ├── database.py            # SQLite CRUD for documents
│   ├── ingest.py              # Load from DB, chunk, embed, vectorstore
│   ├── rag.py                 # LLM + retriever + Q&A
│   └── evaluation.py          # LLM-as-a-Judge (groundedness & relevance)
│
├── examples/                  # Step-by-step scripts
│   ├── step_01_init_db.py     # Import .txt files → SQLite
│   ├── step_02_vectorstore.py # SQLite → ChromaDB embeddings
│   ├── step_03_ask.py         # Ask questions
│   └── step_04_evaluate.py    # Evaluate answer quality
│
├── knowledge_base/            # Source .txt documents (5 topics)
├── config.example.json        # Template for API credentials
└── requirements.txt
```

### Knowledge Base Topics

1. Foundations of Agentic AI Systems
2. LLM-Based Agent Frameworks
3. Retrieval-Augmented Generation
4. Multi-Agent AI Systems
5. Evaluation, Safety, and Ethics

## Setup

```bash
# 1. Clone the repository
git clone https://github.com/SlamaImen/ai_research_synthesis_rag_database.git
cd ai_research_synthesis_rag_database

# 2. Create a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your API key
copy config.example.json config.json
# Edit config.json and add your OpenAI API key
```

## Usage

Run each step in order:

```bash
# Step 1 — Import .txt documents into SQLite database
python -m examples.step_01_init_db

# Step 2 — Create embeddings and store in ChromaDB (requires API key)
python -m examples.step_02_vectorstore

# Step 3 — Ask questions to the RAG system
python -m examples.step_03_ask

# Step 4 — Evaluate answer quality (groundedness + relevance)
python -m examples.step_04_evaluate
```

You can also ask a custom question:

```bash
python -m examples.step_03_ask "What are the core components of an Agentic AI system?"
```

## Pipeline

| Step | Script | Description |
|------|--------|-------------|
| 1 | `step_01_init_db.py` | Parse `.txt` files and store in SQLite (`knowledge_base.db`) |
| 2 | `step_02_vectorstore.py` | Load from DB, chunk with tiktoken (1000 tokens, 200 overlap), embed with `text-embedding-ada-002`, store in ChromaDB |
| 3 | `step_03_ask.py` | Retrieve top-10 similar chunks and generate answer with `gpt-4o-mini` |
| 4 | `step_04_evaluate.py` | LLM-as-a-Judge scoring on **Groundedness** and **Relevance** (1–5 scale) |

## Technologies

- **LangChain** — orchestration and document processing
- **OpenAI GPT-4o-mini** — generation and evaluation
- **OpenAI text-embedding-ada-002** — embeddings
- **ChromaDB** — vector store
- **SQLite** — document storage
