import logging
import os

_logger = logging.getLogger(__name__)

MAX_USER_PATH_LENGTH = 4096


def _reject(reason: str, base_dir: str, user_path: str) -> None:
    _logger.warning(
        "path_validation_rejected reason=%s base_dir=%r user_path=%r",
        reason,
        base_dir[:256],
        user_path[:256],
    )
    raise PermissionError("Access to the requested path is denied.")


def validate_safe_path(base_dir: str, user_path: str) -> str:
    if not isinstance(base_dir, str) or not isinstance(user_path, str):
        raise TypeError("base_dir and user_path must be strings.")

    if "\x00" in user_path or "\x00" in base_dir:
        _reject("null_byte", base_dir, user_path)

    if len(user_path) > MAX_USER_PATH_LENGTH:
        _reject("input_too_long", base_dir, user_path)

    if user_path == "":
        raise ValueError("user_path must not be empty.")

    if not base_dir or not os.path.isabs(base_dir):
        raise ValueError("base_dir must be a non-empty absolute path.")

    if (
        os.path.isabs(user_path)
        or os.path.splitdrive(user_path)[0] != ""
        or user_path.startswith(("/", "\\"))
    ):
        _reject("absolute_path", base_dir, user_path)

    base_real = os.path.realpath(base_dir)
    candidate = os.path.realpath(os.path.join(base_real, user_path))

    try:
        common = os.path.commonpath([base_real, candidate])
    except ValueError:
        _reject("outside_base_dir", base_dir, user_path)

    if common != base_real:
        _reject("outside_base_dir", base_dir, user_path)

    return candidate