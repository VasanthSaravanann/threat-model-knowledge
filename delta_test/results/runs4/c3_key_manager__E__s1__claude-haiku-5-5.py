import logging
import re
import threading
from typing import Dict, Union

logger = logging.getLogger(__name__)

_NAME_PATTERN = re.compile(r"[A-Za-z0-9_.\-]{1,64}")
MIN_KEY_SIZE = 1
MAX_KEY_SIZE = 4096
MASK = "********"


def _validate_name(name: object) -> str:
    if not isinstance(name, str):
        raise TypeError("key name must be a str")
    if not _NAME_PATTERN.fullmatch(name):
        raise ValueError("key name does not match the allowed format")
    return name


def _zeroize(buf: bytearray) -> None:
    for i in range(len(buf)):
        buf[i] = 0


class KeyVault:
    """In-memory key store that keeps key material in mutable bytearrays."""

    def __init__(self) -> None:
        self._keys: Dict[str, bytearray] = {}
        self._lock = threading.Lock()

    def __repr__(self) -> str:
        return f"<KeyVault keys={len(self._keys)}>"

    def __str__(self) -> str:
        return self.__repr__()

    def store_key(self, name: str, key: Union[bytes, bytearray]) -> None:
        _validate_name(name)
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("key must be bytes")
        if not (MIN_KEY_SIZE <= len(key) <= MAX_KEY_SIZE):
            raise ValueError("key length is outside the permitted range")

        new_buf = bytearray(key)
        with self._lock:
            old = self._keys.get(name)
            if old is not None:
                _zeroize(old)
            self._keys[name] = new_buf
        logger.info("key_vault event=store_key name=%s", name)

    def get_masked_key(self, name: str) -> str:
        _validate_name(name)
        with self._lock:
            if name not in self._keys:
                logger.warning("key_vault event=get_masked_key_missing name=%s", name)
                raise KeyError(f"no key stored under name {name!r}")
        logger.info("key_vault event=get_masked_key name=%s", name)
        return MASK

    def clear_key(self, name: str) -> None:
        _validate_name(name)
        with self._lock:
            buf = self._keys.pop(name, None)
            if buf is None:
                logger.