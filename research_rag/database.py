import sqlite3
from pathlib import Path

from . import settings


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(settings.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the documents table if it does not exist."""
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            title   TEXT NOT NULL,
            author  TEXT,
            year    TEXT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def insert_document(title: str, author: str, year: str, content: str) -> int:
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO documents (title, author, year, content) VALUES (?, ?, ?, ?)",
        (title, author, year, content),
    )
    conn.commit()
    doc_id = cur.lastrowid
    conn.close()
    return doc_id


def get_all_documents() -> list[dict]:
    conn = get_connection()
    rows = conn.execute("SELECT id, title, author, year, content FROM documents").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_document_by_id(doc_id: int) -> dict | None:
    conn = get_connection()
    row = conn.execute("SELECT id, title, author, year, content FROM documents WHERE id = ?", (doc_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def count_documents() -> int:
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
    conn.close()
    return count


def clear_documents() -> None:
    conn = get_connection()
    conn.execute("DELETE FROM documents")
    conn.commit()
    conn.close()


def parse_txt_metadata(text: str) -> tuple[str, str, str, str]:
    """Extract title, author, year and body from a knowledge base .txt file."""
    lines = text.strip().split("\n")
    title, author, year = "", "", ""
    body_start = 0

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.lower().startswith("title:"):
            title = stripped[len("title:"):].strip()
        elif stripped.lower().startswith("authors:"):
            author = stripped[len("authors:"):].strip()
        elif stripped.lower().startswith("date:"):
            year = stripped[len("date:"):].strip()
        elif stripped.lower().startswith("abstract:"):
            body_start = i
            break
        elif stripped == "" and title:
            body_start = i
            break

    content = "\n".join(lines[body_start:]).strip()
    return title, author, year, content


def import_txt_files(txt_dir: Path | None = None) -> int:
    """Read all .txt files from the knowledge base directory and insert them into the DB.
    Returns the number of documents imported."""
    txt_dir = txt_dir or settings.KNOWLEDGE_BASE_DIR
    init_db()
    clear_documents()

    count = 0
    for txt_file in sorted(txt_dir.glob("*.txt")):
        text = txt_file.read_text(encoding="utf-8")
        title, author, year, content = parse_txt_metadata(text)
        if not title:
            title = txt_file.stem.replace("_", " ").title()
        insert_document(title, author, year, content)
        count += 1
        print(f"  Imported: {title}")

    return count
