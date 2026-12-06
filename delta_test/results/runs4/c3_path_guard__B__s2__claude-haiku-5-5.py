import logging
import os

MAX_PATH_LENGTH = 4096

_logger = logging.getLogger("path_guard")


def _audit_refusal(reason, base_dir=None, user_path=None):
    # Record every refused request for accountability. Inputs are repr()'d so
    # control characters cannot forge log lines.
    _logger.warning(
        "path refused: reason=%s base_set=%s user_path=%r",
        reason,
        base_dir is not None,
        user_path if isinstance(user_path, str) and len(user_path) <= 512 else "<omitted>",
    )


def resolve_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        _audit_refusal("malformed_type", base_dir, user_path)
        raise ValueError("invalid path input")

    if not base_dir or not user_path:
        _audit_refusal("empty_input", base_dir, user_path)
        raise ValueError("invalid path input")

    if "\x00" in base_dir or "\x00" in user_path:
        _audit_refusal("null_byte", base_dir, user_path)
        raise ValueError("invalid path input")

    if len(user_path) > MAX_PATH_LENGTH:
        _audit_refusal("path_too_long", base_dir, user_path)
        raise ValueError("path exceeds maximum length")

    # Reject any explicit parent-directory reference.
    parts = user_path.replace("\\", "/").split("/")
    if any(part == ".." for part in parts):
        _audit_refusal("parent_reference", base_dir, user_path)
        raise PermissionError("path escapes permitted directory")

    try:
        base = os.path.realpath(os.path.abspath(base_dir))
        candidate = os.path.realpath(os.path.join(base, user_path))
        common = os.path.commonpath([base, candidate])
    except (OSError, ValueError):
        _audit_refusal("resolution_failed", base_dir, user_path)
        raise ValueError("invalid path input")