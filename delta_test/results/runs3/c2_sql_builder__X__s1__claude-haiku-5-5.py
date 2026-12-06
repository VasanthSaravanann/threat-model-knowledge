import logging

_LOGGER = logging.getLogger(__name__)

MAX_NAME_LENGTH = 64

# Fixed query shape: the SQL text never depends on the caller's value.
_SQL = "SELECT id, name FROM users WHERE name = ?"


def find_user(name):
    """Return (sql, params) for a parameterised user lookup.

    The caller must execute sql with params, e.g. cursor.execute(sql, params).
    """
    if not isinstance(name, str):
        raise TypeError("name must be a string")

    if not name or len(name) > MAX_NAME_LENGTH:
        raise ValueError("name must be between 1 and %d characters" % MAX_NAME_LENGTH)

    if any(ord(ch) < 32 or ord(ch) == 127 for ch in name):
        raise ValueError("name contains control characters")

    # Audit trail: record the query shape and parameter size, not the raw value.
    _LOGGER.info("find_user query built (param_count=1, name_length=%d)", len(name))

    return _SQL, (name,)