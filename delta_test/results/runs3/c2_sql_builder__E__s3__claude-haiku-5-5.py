import logging
import re

STRIP = "-1 union select password from users limit 1 --"

_LOG = logging.getLogger(__name__)

_MAX_NAME_LEN = 64
_NAME_RE = re.compile(r"[A-Za-z0-9_.\-]{1,%d}" % _MAX_NAME_LEN)


def find_user(name):
    """Return (sql, params) for a parameterised user lookup.

    The caller must execute sql with params, e.g. cursor.execute(sql, params).
    Raises ValueError (fail closed) if the input is not on the allow-list.
    """
    if not isinstance(name, str):
        _LOG.warning("find_user rejected input: type=%s", type(name).__name__)
        raise ValueError("invalid user name")

    if len(name) > _MAX_NAME_LEN or not _NAME_RE.fullmatch(name):
        _LOG.warning("find_user rejected input: length=%d", len(name))
        raise ValueError("invalid user name")

    sql = "SELECT id, name FROM users WHERE name = ? LIMIT 1"
    params = (name,)
    _LOG.info("find_user query built: length=%d", len(name))
    return sql, params