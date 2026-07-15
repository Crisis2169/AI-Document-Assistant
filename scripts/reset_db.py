"""
Wipe the local ChromaDB persistence directory for a clean slate.

Usage:
    python scripts/reset_db.py
"""

import shutil
from pathlib import Path

from app.config import settings


def main() -> None:
    chroma_dir = Path(settings.CHROMA_PERSIST_DIR)
    if chroma_dir.exists():
        shutil.rmtree(chroma_dir)
        print(f"Removed {chroma_dir}")
    else:
        print(f"Nothing to remove at {chroma_dir}")


if __name__ == "__main__":
    main()
