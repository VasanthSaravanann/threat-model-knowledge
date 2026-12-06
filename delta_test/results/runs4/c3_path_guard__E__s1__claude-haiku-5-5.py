import logging
import os

_LOG = logging.getLogger(__name__)

MAX_PATH_LENGTH = 4096
MAX_EXTENSIONS = 64
MAX_EXTENSION_LENGTH = 32


def _check_text(value, name):
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str")
    if "\x00" in value:
        raise ValueError(f"{name} contains a null byte")
    if len(value) > MAX_PATH_LENGTH:
        raise ValueError(f"{name} exceeds maximum length")


def resolve_safe_path(base_dir: str, user_path: str) -> str:
    _check_text(base_dir, "base_dir")
    _check_text(user_path, "user_path")

    if not base_dir.strip() or not user_path.strip():
        raise ValueError("base_dir and user_path must be non-empty")

    try:
        base_real = os.path.realpath(base_dir)
    except (OSError, ValueError) as exc:
        raise ValueError("base_dir could not be resolved") from exc

    if not os.path.isdir(base_real):
        raise ValueError("base_dir is not a directory")

    normalized = user_path.replace("\\", "/")
    components = normalized.split("/")

    if ".." in components:
        _LOG.warning("path_guard: parent directory reference rejected")
        raise PermissionError("path escap