"""
Step 2: Create embeddings and store the chunks in ChromaDB (calls the embedding API, run once).
    python -m examples.step_02_vectorstore
"""
from research_rag import ingest
from research_rag.config import load_credentials


def main() -> None:
    load_credentials()
    docs = ingest.load_documents_from_db()
    chunks = ingest.split_documents(docs)
    print(f"Embedding {len(chunks)} chunks... (this takes a few minutes)")
    store = ingest.build_vectorstore(chunks)
    print(f"Stored {len(store.get()['ids'])} chunks in chroma_db/")


if __name__ == "__main__":
    main()
