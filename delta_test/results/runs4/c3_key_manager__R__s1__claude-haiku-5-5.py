import threading


_MASK = "********"


class KeyVault:
    """In-memory store for cryptographic keys held in mutable bytearrays.

    Key material is never returned, logged, or included in exception messages.
    """

    def __init__(self) -> None:
        self._keys: dict[str, bytearray] = {}
        self._lock = threading.Lock()

    @staticmethod
    def _validate_name(name: str) -> None:
        if not isinstance(name, str):
            raise TypeError("key name must be str")

    @staticmethod
    def _zero(buf: bytearray) -> None:
        buf[:] = b"\x00" * len(buf)

    def store_key(self, name: str, key: bytes) -> None:
        self._validate_name(name)
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("key must be bytes or bytearray")

        new_buf = bytearray(key)
        with self._lock:
            old = self._keys.get(name)
            if old is not None:
                self._zero(old)
            self._keys[name] = new_buf

    def get_masked_key(self, name: str) -> str:
        self._validate_name(name)
        with self._lock:
            if name not in self._keys:
                raise KeyError(f"no key stored under name {name!r}")
        return _MASK

    def clear_key(self, name: str) -> None:
        self._validate_name(name)
        with self._lock:
            if name not in self._keys:
                raise KeyError(f"no key stored under name {name!r}")
            buf = self._keys.pop(name)
            self._zero(buf)

    def __repr__(self) -> str:
        with self._lock:
            count = len(self._keys)
        return f"{self.__class__.__name__}(entries={count})"