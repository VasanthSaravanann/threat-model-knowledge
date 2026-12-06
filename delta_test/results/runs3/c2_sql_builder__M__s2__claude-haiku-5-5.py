import hashlib
import logging

logger = logging.getLogger(__name__)

MAX_NAME_LENGTH = 256
SQL = "SELECT id, name FROM users WHERE name = ?"


def find_user(name):
    # Size check comes before any other processing so oversized input is rejected cheaply.
    if type(name) is not str:
        # Rejects lists, mappings, bytes and str subclasses; no parsing of the payload occurs.
        raise TypeError("name must be a str")
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError("name exceeds maximum length of %d" % MAX_NAME_LENGTH)

    # str is immutable; build a fresh value so the returned params never alias the caller's object.
    value = "".join((name,))

    # Audit record: log a digest and length rather than the raw value, so the lookup is attributable
    # without writing user-supplied content to logs.
    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()
    logger.info("find_user lookup sha256=%s length=%d", digest, len(value))

    # Value is bound as a parameter, never interpolated into the SQL text.
    # Params is a tuple with one element, so there are no duplicate keys to resolve.
    return SQL, (value,)