import logging

logger = logging.getLogger(__name__)

MAX_NAME_LENGTH = 64

# Fixed query shape. Only the bound parameter varies; the SQL text never does.
# The password column is intentionally not selected.
_FIND_USER_SQL = "SELECT id, name FROM users WHERE name = ?"


def _validate_name(name):
    if not isinstance(name, str):
        raise ValueError("invalid user name")
    if not 1 <= len(name) <= MAX_NAME_LENGTH:
        raise ValueError("invalid user name")
    # Reject control characters (including NUL and newlines) without using a regex.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in name):
        raise ValueError("invalid user name")
    return name


def find_user(name):
    """Return (sql, params) for a parameterised user lookup.

    The caller executes sql with params. The name is always bound as a value,
    so quotes, wildcards, and SQL keywords are treated as literal data.
    """
    try:
        name = _validate_name(name)
    except ValueError:
        # Do not echo the input or any SQL in the error.
        logger.warning("find_user rejected input (failed validation)")
        raise ValueError("invalid user name") from None

    params = (name,)
    # Log the statement template and the parameter length, not the raw value,
    # to keep an audit trail without log injection or data leakage.
    logger.info("find_user query=%r param_len=%d", _FIND_USER_SQL, len(name))
    return _FIND_USER_SQL, params