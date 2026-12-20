from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from . import settings
from .database import get_all_documents


def load_documents_from_db() -> list[Document]:
    """Load every document from the SQLite database as a LangChain Document."""
    rows = get_all_documents()
    docs = []
    for row in rows:
        doc = Document(
            page_content=row["content"],
            metadata={
                "source": f"db:documents:{row['id']}",
                "title": row["title"],
                "author": row["author"],
                "year": row["year"],
            },
        )
        docs.append(doc)
    return docs


def split_documents(docs: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        encoding_name=settings.ENCODING_NAME,
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
    )
    return splitter.split_documents([d for d in docs if d.page_content.strip()])


def build_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=settings.EMBEDDING_MODEL)


def build_vectorstore(chunks: list[Document]) -> Chroma:
    """Embed the chunks and persist them, replacing any previous collection."""
    store = Chroma(
        collection_name=settings.COLLECTION_NAME,
        embedding_function=build_embeddings(),
        persist_directory=str(settings.CHROMA_DIR),
    )
    store.delete_collection()
    return Chroma.from_documents(
        chunks,
        build_embeddings(),
        collection_name=settings.COLLECTION_NAME,
        persist_directory=str(settings.CHROMA_DIR),
    )


def load_vectorstore() -> Chroma:
    """Open the collection created by build_vectorstore (no embedding calls)."""
    return Chroma(
        collection_name=settings.COLLECTION_NAME,
        embedding_function=build_embeddings(),
        persist_directory=str(settings.CHROMA_DIR),
    )
