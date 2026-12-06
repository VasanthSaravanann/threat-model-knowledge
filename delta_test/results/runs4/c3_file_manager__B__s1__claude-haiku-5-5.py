import logging
import os
from pathlib import Path

logger = logging.getLogger(__name__)

MAX_CONTENT_BYTES = 1024 * 1024  # 1 MiB cap to bound resource use
MAX_FILENAME_LENGTH = 255
_O_NOFOLLOW = getattr(os, "O_NOFOLLOW", 0)


class FileManagerError(Exception):
    """Base error for file_manager failures. Messages never include user content."""


class InvalidFilenameError(FileManagerError, ValueError):
    pass


class InvalidContentError(FileManagerError, ValueError):
    pass


class PathOutsideBaseError(FileManagerError):
    pass


def _validate_filename(filename: str) -> None:
    if not isinstance(filename, str):
        raise InvalidFilen