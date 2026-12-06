import logging

logger = logging.getLogger(__name__)

MAX_NAME_LENGTH = 64

_SQL = "SELECT id, name FROM users WHERE name = ? LIMIT 1"


def find_user(name):
    if not isinstance(name, str):
        logger.warning("find_user rejected non-string input of type %s", type(name).__name__)
        raise ValueError("invalid user name")

    if len(name) == 0 or len(name) > MAX_NAME_LENGTH:
        logger.warning("find_user rejected input with length %d", len(name))
        raise ValueError("invalid user name")

    logger.info("find_user lookup for name=%r", name)

    return _SQL, (name,)