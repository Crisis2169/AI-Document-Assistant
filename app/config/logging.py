"""
Centralized logging configuration.

Called once at application startup so every module can obtain a
consistently formatted logger via `logging.getLogger(__name__)`.
"""

import logging
import sys

from app.config.settings import settings


def setup_logging() -> None:
    """Configure root logging handlers, formatting, and level."""
    log_level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)

    # Avoid duplicate handlers on reload (e.g. uvicorn --reload)
    root_logger.handlers.clear()
    root_logger.addHandler(handler)

    logging.getLogger("uvicorn.access").setLevel(log_level)
