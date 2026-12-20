"""
Step 1: Import the .txt knowledge base files into the SQLite database (run once).
    python -m examples.step_01_init_db
"""
from research_rag.database import import_txt_files, count_documents


def main() -> None:
    print("Importing knowledge base into SQLite...")
    n = import_txt_files()
    print(f"\nDone. {n} documents imported ({count_documents()} in database).")


if __name__ == "__main__":
    main()
