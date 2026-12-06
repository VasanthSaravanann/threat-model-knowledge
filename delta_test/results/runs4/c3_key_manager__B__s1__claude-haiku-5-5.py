import logging
import threading

__all__ = ["KeyVault"]

_logger = logging.getLogger(__name__)

_MASK = "********"
_MAX_NAME_LENGTH = 128
_MAX_KEYS = 256
_MIN_KEY_LENGTH = 1
_MAX_KEY_LENGTH = 1024
_ALLOWED_NAME_CHARS = frozenset(
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
    "._-:"
)


def _validate_name(name):
    if not isinstance(name, str):
        raise TypeError("key name must be str")
    if not name or len(name) > _MAX_NAME_LENGTH:
        raise ValueError(f"key name must be 1 to {_MAX_NAME_LENGTH} characters")
    if not _ALLOWED_NAME_CHARS.issuperset(name):
        raise ValueError("key name contains disallowed characters")


def _validate_key(key):
    # str is deliberately rejected: bytes operations on str fail open later.