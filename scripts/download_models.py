"""
Pull required local models via Ollama before first run.

Usage:
    python scripts/download_models.py
"""

import subprocess

from app.config import settings


def main() -> None:
    print(f"Pulling Ollama model: {settings.OLLAMA_MODEL_NAME}")
    subprocess.run(["ollama", "pull", settings.OLLAMA_MODEL_NAME], check=True)


if __name__ == "__main__":
    main()
