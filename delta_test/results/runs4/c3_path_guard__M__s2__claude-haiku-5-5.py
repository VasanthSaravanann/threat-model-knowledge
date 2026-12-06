import logging
import os

_logger = logging.getLogger(__name__)

MAX_PATH_LENGTH = 4096
_SHELL_METACHARS = frozenset(";|&$`<>*?\"'()[]{}!#~^")


def _log_rejection(reason, value):
    safe_value = repr(value[:128]) if isinstance(value, str) else repr(type(value))
    _logger.warning("path rejected: %s (input=%s)", reason, safe_value)


def _has_control_chars(value):
    return any(ord(ch) < 32 or ord(ch) == 127 for ch in value)