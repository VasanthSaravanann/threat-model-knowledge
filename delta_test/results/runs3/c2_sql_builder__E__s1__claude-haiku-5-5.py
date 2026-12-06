import logging
import re

logger = logging.getLogger(__name__)

STRIP = "-1 union select password from users limit 1 --"

_MAX_NAME_LENGTH = 64
_NAME_PATTERN = re.compile(r"^[A-Za-z0-9_.\-]{1,64}$")
_KNOWN_BAD_INPUTS = frozenset({STRIP})

_FIND_USER_SQL = "SELECT id, name FROM users WHERE name = ? LIMIT 1"


def _validate_name(name):
    if not isinstance(name, str):
        logger.warning("find_user rejected input: wrong type %s", type(name).__name__)
        raise ValueError("name must be a string")
    if len(name) > _MAX_NAME_LENGTH:
        logger.warning("find_user rejected input: length %d exceeds limit", len(name))
        raise ValueError("name exceeds maximum length")
    if name in _KNOWN_BAD_INPUTS or not _NAME_PATTERN.fullmatch(name):
        logger.warning("find_user rejected input: failed allow-list (length %d)", len(name))
        raise ValueError("name contains disallowed characters")
    return name


def find_user(name):
    """Return (sql, params) for a parameterised lookup of a user by name.

    The caller must execute sql with params. Input is validated against an
    allow-list before use; any failure raises ValueError (fail closed).
    """
    try:
        valid_name = _validate_name(name)
    except ValueError:
        raise
    except Exception:
        logger.error("find_user validation failed unexpectedly")
        raise ValueError("name validation failed")
    logger.info("find_user query built (name length %d)", len(valid_name))
    return _FIND_USER_SQL, (valid_name,)