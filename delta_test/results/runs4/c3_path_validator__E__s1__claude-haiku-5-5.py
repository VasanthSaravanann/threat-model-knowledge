import logging
import os

logger = logging.getLogger(__name__)

MAX_PATH_LENGTH = 4096


def validate_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("base_dir and user_path must be strings")

    if not base_dir or not os.path.isabs(base_dir):
        raise ValueError("base_dir must be a non-empty absolute path")

    if "\x00" in base_dir or "\x00" in user_path:
        logger.warning("Rejected path containing null byte: %r", user_path[:128])
        raise PermissionError("Invalid path")

    if len(user_path) > MAX_PATH_LENGTH:
        logger.warning("Rejected overlong path input of length %d", len(user_path))
        raise PermissionError("Invalid path")

    drive, _ = os.path.splitdrive(user_path)
    if (
        os.path.isabs(user_path)
        or user_path.startswith(("/", "\\"))
        or drive
    ):
        logger.warning("Rejected absolute path input: %r", user_path[:128])
        raise PermissionError("Absolute paths are not permitted")

    try:
        real_base = os.path.realpath(base_dir)
        candidate = os.path.realpath(os.path.join(real_base, user_path))
        common = os.path.commonpath([real_base, candidate])
    except (OSError, ValueError) as exc:
        logger.warning("Path validation failed closed: %s", type(exc).__name__)
        raise PermissionError("Invalid path") from None

    if common != real_base:
        logger.warning("Path traversal attempt blocked: %r", user_path[:128])
        raise PermissionError("Path escapes base directory")

    return candidate