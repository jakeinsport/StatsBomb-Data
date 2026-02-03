import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
# from typing import Optional


LOGGER_NAME = "sbanalyst"


def get_logger(name: str) -> logging.Logger:
    """
    Get a namespaced logger.
    Usage: log = get_logger(__name__)
    """
    if name.startswith(LOGGER_NAME):
        return logging.getLogger(name)
    return logging.getLogger(f"{LOGGER_NAME}.{name}")


def configure_logging(
    level: int = logging.INFO,
    log_to_console: bool = True,
    log_to_file: bool = False,
    log_dir: str = "logs",
    filename: str = "sbanalyst.log",
    max_bytes: int = 5_000_000,
    backup_count: int = 3,
) -> None:
    """
    Optional helper for users/apps to configure logging.
    Library users can call this explicitly.

    - Rotating file logs are useful for long runs.
    - Safe to call multiple times (won't duplicate handlers).
    """
    root = logging.getLogger(LOGGER_NAME)
    root.setLevel(level)

    # Prevent duplicate handlers when configure_logging is called repeatedly
    if getattr(root, "_configured", False):
        return

    fmt = logging.Formatter(fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s")     # noqa

    if log_to_console:
        sh = logging.StreamHandler()
        sh.setLevel(level)
        sh.setFormatter(fmt)
        root.addHandler(sh)

    if log_to_file:
        Path(log_dir).mkdir(parents=True, exist_ok=True)
        fh = RotatingFileHandler(
            Path(log_dir) / filename,
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding="utf-8",
        )
        fh.setLevel(level)
        fh.setFormatter(fmt)
        root.addHandler(fh)

    root._configured = True  # type: ignore[attr-defined]

