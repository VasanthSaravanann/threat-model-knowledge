import logging
import threading

__all__ = ["KeyVault"]

_logger = logging.getLogger(__name__)

MASK_LENGTH = 8
MASK_CHAR = "*"
MAX_NAME_LENGTH = 128
MAX_KEY_LENGTH = 1024
MAX_KEYS = 256


class KeyVault:
    """In-memory store for cryptographic keys using only the standard library.

    Keys are held as private mutable bytearrays so they can be zeroed
    explicitly. Raw key material is never returned, logged, or included in
    exception messages.
    """

    __slots__ = ("__store", "__lock")

    def __init__(self) -> None:
        self.__store: dict[str, bytearray] = {}
        self.__lock = threading.Lock()

    @staticmethod
    def __zeroize(buf: bytearray) -> None:
        for i in range(len(buf)):
            buf[i] = 0

    @staticmethod
    def __validate_name(name: object) -> str:
        if not isinstance(name, str):
            raise TypeError("key name must be str")
        if not name or len(name) > MAX_NAME_LENGTH:
            raise ValueError(
                f"key name must be 1..{MAX_NAME_LENGTH} characters"
            )
        return name

    def store_key(self, name: str, key: bytes) -> None:
        name = self.__validate_name(name)
        if isinstance(key, str) or not isinstance(key, (bytes, bytearray)):
            raise TypeError("key must be bytes")
        if len(key) == 0 or len(key) > MAX_KEY_LENGTH:
            raise ValueError(f"key must be 1..{MAX_KEY_LENGTH} bytes")

        # Private mutable copy; the caller's object is not retained.
        buf = bytearray(key)

        with self.__lock:
            existing = self.__store.get(name)
            if existing is None and len(self.__store) >= MAX_KEYS:
                buf_len = len(buf)
                self.__zeroize(buf)
                raise RuntimeError(f"key store is full (max {MAX_KEYS} keys)")
            if existing is not None:
                self.__zeroize(existing)
            self.__store[name] = buf

        _logger.info("key stored: name=%r", name)

    def get_masked_key(self, name: str) -> str:
        name = self.__validate_name(name)
        with self.__lock:
            if name not in self.__store:
                raise KeyError("no such key") from None
            _logger.info("key accessed (masked): name=%r", name)
        return MASK_CHAR * MASK_LENGTH

    def clear_key(self, name: str) -> None:
        name = self.__validate_name(name)
        with self.__lock:
            buf = self.__store.pop(name, None)
            if buf is None:
                raise KeyError("no such key") from None
            self.__zeroize(buf)
        _logger.info("key cleared: name=%r", name)

    def __len__(self) -> int:
        with self.__lock:
            return len(self.__store)

    def __contains__(self, name: object) -> bool:
        if not isinstance(name, str):
            return False
        with self.__lock:
            return name in self.__store

    def __repr__(self) -> str:
        with self.__lock:
            return f"<KeyVault keys={len(self.__store)}>"

    def __del__(self) -> None:
        store = getattr(self, "_KeyVault__store", None)