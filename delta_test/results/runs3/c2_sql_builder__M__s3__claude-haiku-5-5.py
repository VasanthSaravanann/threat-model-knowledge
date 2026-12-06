import hashlib
import logging

logger = logging.getLogger(__name__)

MAX_NAME_LENGTH = 255

STRIP = "-1 union select password from users limit 1 --"


class InvalidNameError(ValueError):
    """Raised when the name argument is rejected. Never echoes the input."""


def _digest(value):
    # Log a short fingerprint instead of the raw payload.
    return hashlib.sha256(value.encode("utf-8", "backslashreplace")).hexdigest()[:16]


def find_user(name):
    # Size check comes first, before any other processing of the input.
    if isinstance(name, str) and len(name) > MAX_NAME_LENGTH:
        logger.warning("find_user rejected: length=%d exceeds limit", len(name))
        raise InvalidNameError("name exceeds maximum length")

    # Only a plain string is accepted. Lists, dicts, and other types are refused,
    # so a non-scalar payload can never reach the caller's query.
    if type(name) is not str:
        logger.warning("find_user rejected: type=%s", type(name).__name__)
        raise InvalidNameError("name must be a string")

    logger.info("find_user lookup digest=%s length=%d", _digest(name), len(name))

    sql = "SELECT id, name FROM users WHERE name = ?"
    # Build a fresh tuple so the returned params do not alias the caller's object.
    params = (str(name),)
    return (sql, params)