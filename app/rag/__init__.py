"""
RAG (Retrieval-Augmented Generation) package.

Each subpackage owns exactly one stage of the pipeline:

    loader/     -> extract raw text from source documents (PyMuPDF)
    splitter/   -> split text into chunks
    embedder/   -> generate vector embeddings (HuggingFace)
    retriever/  -> similarity search against the vector store
    generator/  -> prompt construction + LLM call (Ollama)
    pipeline/   -> orchestrates the above into a single RAG flow

Left empty in Episode 1. Populated incrementally starting Episode 2.
"""
