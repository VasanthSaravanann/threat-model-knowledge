import logging
import os
import re

logger = logging.getLogger(__name__)

MAX_FILENAME_LENGTH = 255
MAX_CONTENT_BYTES = 10 * 1024 * 1024
_FILENAME_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,254}")


class FileManagerError(Exception):
    """Raised when a file operation fails for non-validation reasons."""


def save_user_content(filename: str, content: str, base_dir: str) -> str:
    """
    Persist user content to a new file located inside base_d