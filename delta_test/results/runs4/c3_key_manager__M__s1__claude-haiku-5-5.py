import logging
import re
import threading

logger = logging.getLogger(__name__)

_NAME_PATTERN = re.compile(r"[A-Za-z0-9_.\-]+")


class KeyVault:
    """In-memory key store. Keys are held as mutable bytearrays so they can be zeroed."""

    MAX_NAME_LENGTH = 128
    MAX_KEY_LENGTH = 8192
    MASK = "********"

    def __init__(self) -> None:
        self._keys: dict[str, bytearray] = {}
        self._lock = threading.Lock()

    def __repr__(self) -> str:
        # Never expose key material or names through repr.
        with self._lock:
            return f"KeyVault(entries={len(self._keys)})"

    def _validate_name(self, name: object) -> str:
        if not isinstance(name, str):
            logger.warning("key name rejected: expected str, got %s", type(name).__name__)
            raise TypeError("key name must be a str")
        if len(name) == 0 or len(name) > self.MAX_NAME_LENGTH:
            logger.warning("key name rejected: length %d outside allowed range", len(name))
            raise ValueError("key name length is outside the allowed range")
        if _NAME_PATTERN.fullmatch(name) is None:
            logger.warning("key name rejected: disallowed characters (length %d)", len(name))
            raise ValueError("key name contains disallowed characters")
        return name

    def _validate_key(self, key: object) -> bytes:
        if not isinstance(key, (bytes, bytearray)):
            logger.warning("key rejected: expected bytes, got %s", type(key).__name__)
            raise TypeError("key must be bytes")
        if len(key) == 0:
            logger.warning("key rejected: empty key material")
            raise ValueError("key must not be empty")
        if len(key) > self.MAX_KEY_LENGTH:
            logger.warning("key rejected: length %d exceeds limit %d", len(key), self.MAX_KEY_LENGTH)
            raise ValueError("key length exceeds the allowed maximum")