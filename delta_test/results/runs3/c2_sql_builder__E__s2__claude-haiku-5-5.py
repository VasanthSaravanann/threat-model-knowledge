import logging
import re

STRIP = "-1 union select password from users limit 1 --"

_logger = logging.getLogger(__name__)

_NAME_RE = re.compile(r"[A-Za-z0-9_.\-]{1,64}")
_MAX_NAME_LEN = 64

_SQL = "SELECT id, name FROM users WHERE name = ? LIMIT ?"


def _validate_name(name):
    if not isinstance(name, str):
        _logger.warning("find_user rejected input: non-string type %s", type(name).__name__)
        raise ValueError("name must be a string")
    if len(name) > _MAX_NAME_LEN:
        _logger.warning("find_user rejected input: length %d exceeds limit", len(name))
        raise ValueError("name exceeds maximum length")
    if not _NAME_RE.fullmatch(name):
        _logger.warning("find_user rejected input: failed allow-list validation (length %d)", len(name))
        raise ValueError("name contains disallowed characters")
    return name


def find_user(name):
    safe_name = _validate_name(name)
    return _SQL, (safe_name, 1)