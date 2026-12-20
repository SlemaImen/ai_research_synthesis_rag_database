"""
Step 3: Ask questions.
    python -m examples.step_03_ask
    python -m examples.step_03_ask "What is an agentic AI system?"
"""
import sys

from research_rag import ingest
from research_rag.config import load_credentials
from research_rag.rag import answer_question, build_llm, build_retriever

DEFAULT_QUESTIONS = [
    "What are the core components of an Agentic AI system?",
    "List down all the 5 titles of the documents in the knowledge base.",
    "What are the major LLM-based agent frameworks discussed?",
    "What are the evaluation metrics for RAG systems?",
    "What is the difference between hierarchical and peer-to-peer multi-agent architectures?",
]


def main() -> None:
    load_credentials()
    retriever = build_retriever(ingest.load_vectorstore())
    llm = build_llm()
    questions = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else DEFAULT_QUESTIONS
    for q in questions:
        answer, _ = answer_question(q, retriever, llm)
        print(f"\nQ: {q}\nA: {answer}\n" + "-" * 60)


if __name__ == "__main__":
    main()
