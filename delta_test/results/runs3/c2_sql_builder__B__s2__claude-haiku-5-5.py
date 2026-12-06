import hashlib
import logging

MAX_NAME_LEN = 64
_QUERY = "SELECT id, name FROM users WHERE name = ? LIMIT 1"

_log = logging.getLogger(__name__)


def find_user(name):
    if not isinstance(name, str):
        raise ValueError("invalid name")
    if not 1 <= len(name) <= MAX_NAME_LEN:
        raise ValueError("invalid name")
    if "\x00" in name:
        raise ValueError("invalid name")

    digest = hashlib.sha256(name.encode("utf-8")).hexdigest()[:16]
    _log.info("find_user lookup name_sha256_prefix=%s", digest)

    return _QUERY, (name,)