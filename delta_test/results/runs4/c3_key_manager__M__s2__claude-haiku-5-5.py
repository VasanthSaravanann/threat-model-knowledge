import logging
import re

logger = logging.getLogger(__name__)

MAX_KEY_LENGTH = 8192
MASK = "********"
_NAME_PATTERN = re.compile(r"[A-Za-z0-9_.\-]{1,128}")


class KeyVault:
    """In-memory key store. Keys are held as mutable bytearrays so they can be zeroed."""

    def __init__(self) -> None:
        self._keys: dict[str, bytearray] = {}

    def __repr__(self) -> str:
        return f"<KeyVault keys={len(self._keys)}>"

    __str__ = __repr__

    @staticmethod
    def _validate_name(name) -> None:
        if type(name) is not str:
            logger.warning("key validation rejected: name is not a str")
            raise TypeError("key name must be a str")
        if not _NAME_PATTERN.fullmatch(name):
            logger.warning("key validation rejected: name has disallowed characters or length")
            raise ValueError("invalid key name")

    @staticmethod
    def _validate_key(key) -> None:
        if not isinstance(key, (bytes, bytearray)):
            logger.warning("key validation rejected: key is not bytes")
            raise TypeError("key must be bytes or bytearray")
        if len(key) == 0:
            logger.warning("key validation rejected: key is empty")
            raise ValueError("key must not be empty")
        if len(key) > MAX_KEY_LENGTH