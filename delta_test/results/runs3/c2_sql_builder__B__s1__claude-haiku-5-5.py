import hashlib
import logging

MAX_NAME_LEN = 64

_LOG = logging.getLogger(__name__)

_SQL = "SELECT id, name FROM users WHERE name = ?"


def find_user(name):
    if not isinstance(name, str):
        raise ValueError("invalid user name")
    if not 1 <= len(name) <= MAX_NAME_LEN:
        raise ValueError("invalid user name")

    digest = hashlib.sha256(name.encode("utf-8")).hexdigest()[:16]
    _LOG.info("user lookup query_id=find_user name_sha256=%s", digest)

    return _SQL, (name,)