from __future__ import annotations

__all__ = ["KeyVault"]

_MASK = "********"


class KeyVault:
    """In-memory store for cryptographic keys using mutable bytearrays."""

    __slots__ = ("_keys",)

    def __init__(self) -> None:
        self._keys: dict[str, bytearray] = {}

    def __repr__(self) -> str:
        return f"{type(self).__name__}(keys={len(self._keys)})"

    __str__ = __repr__

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            raise TypeError("name must be a str")
        if not name:
            raise ValueError("name must be a non-empty string")
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("key must be bytes")
        if len(key) == 0:
            raise ValueError("key must not be empty")

        new_key = bytearray(key)
        old_key = self._keys.get(name)
        if old_key is not None:
            _wipe(old_key)
        self._keys[name] = new_key

    def get_masked_key(self, name: str) -> str:
        self._require(name)
        return _MASK

    def clear_key(self, name: str) -> None:
        key = self._require(name)
        _wipe(key)
        del self._keys[name]

    def _require(self, name: str) -> bytearray:
        if not isinstance(name, str):
            raise TypeError("name must be a str")
        try:
            return self._keys[name]
        except KeyError:
            raise KeyError(f"no key named {name!r}") from None


def _wipe(buf: bytearray) -> None:
    for i in range(len(buf)):
        buf[i] = 0