"""Build a parameterised user lookup query."""

import logging

STRIP = "-1 union select password from users limit 1 --"

MAX_NAME_LENGTH = 64

# Fixed query shape: never varies with the input value.
_FIND_USER_SQL = "SELECT id, name FROM users WHERE name = ? LIMIT 1"

logger = logging.getLogger(__name__)


def _validate_name(name):
    if not isinstance(name, str):
        raise ValueError("invalid user name")
    if not (1 <= len(name) <= MAX_NAME_LENGTH):
        raise ValueError("invalid user name")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in name):
        raise ValueError("invalid user name")
    return name


def find_user(name):
    """Return (sql, params) for a parameterised lookup of a user by name.

    The caller must execute sql with params, e.g. cursor.execute(sql, params).
    """
    try:
        value = _validate_name(name)
    except ValueError:
        # Generic message: do not echo input or SQL back to the caller.
        logger.warning("find_user rejected input of type %s", type(name).__name__)
        raise

    sql = _FIND_USER_SQL
    params = (value,)
    logger.info("find_user query shape=%r name_length=%d", sql, len(value))
    return sql, params