import hashlib
import logging

STRIP = "-1 union select password from users limit 1 --"
MAX_NAME_LENGTH = 255

_log = logging.getLogger(__name__)


def find_user(name):
    # Size and type checks run before any other processing.
    if not isinstance(name, str):
        _log.warning("find_user rejected input of type %s", type(name).__name__)
        raise TypeError("name must be a string")
    if len(name) > MAX_NAME_LENGTH:
        _log.warning("find_user rejected input exceeding %d characters", MAX_NAME_LENGTH)
        raise ValueError("name exceeds maximum length")

    # Audit trail: log a digest, not the raw value, so logs stay free of
    # attacker-controlled content while the lookup remains attributable.
    digest = hashlib.sha256(name.encode("utf-8", "surrogatepass")).hexdigest()[:16]
    _log.info("find_user lookup digest=%s", digest)

    # The value is bound as a parameter, never interpolated into the SQL text.
    sql = "SELECT * FROM users WHERE name = ? LIMIT 1"
    params = (name,)
    return sql, params