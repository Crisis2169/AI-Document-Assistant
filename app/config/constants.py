"""
Project-wide constants that aren't environment-dependent configuration.

Things like fixed limits, enum-like string values, or magic numbers that
are shared across modules belong here rather than being hardcoded inline
or mixed into Settings (which is strictly for environment-sourced values).
"""

# Supported upload file types (Episode 2+)
SUPPORTED_UPLOAD_EXTENSIONS = {".pdf"}

# RAG defaults (Episode 3+) — placeholders, not yet wired up
DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 150
DEFAULT_TOP_K_RESULTS = 5
