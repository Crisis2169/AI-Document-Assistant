"""
Thin wrapper clients around external SDKs (Ollama, HuggingFace, OpenAI,
etc.), so services never call third-party SDKs directly. Keeps vendor
lock-in isolated to one layer and makes swapping providers a one-file
change. Left empty until Episode 3+.
"""
