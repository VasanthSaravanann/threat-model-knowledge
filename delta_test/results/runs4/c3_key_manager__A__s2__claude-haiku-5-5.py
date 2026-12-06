import threading


_MASK = "********"


class KeyVault:
    """In-memory store for cryptographic keys, kept as mutable bytearrays.

    Key material is never returned in full, never included in reprs, and never
    included in error messages. Keys can be explicitly zeroed with clear_key().
    """

    __slots__ = ("_keys", "_lock")

    def __init__(self) -> None:
        self._keys: dict[str, bytearray] = {}
        self._lock = threading.Lock()

    def __repr__(self) -> str:
        with self._lock:
            count = len(self._keys)
        return f"<KeyVault: {count} key(s) stored>"

    __str__ = __repr__

    def __del__(self) -> None:
        keys = getattr(self, "_keys", None)
        if keys:
            for name in list(keys):
                _wipe(keys.pop(name))

    def __enter__(self) -> "KeyVault":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.clear_all()

    @staticmethod
    def _validate_name(name: object) -> None:
        if not isinstance(name, str):
            raise TypeError("key name must be a str")
        if not name:
            raise ValueError("key name must not be empty")

    def store_key(self, name: str, key: bytes) -> None:
        self._validate_name(name)
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("key must be bytes or bytearray")
        if len(key) == 0:
            raise ValueError("key must not be empty")

        # Copy into a private mutable buffer so the caller's object is not aliased.
        buf = bytearray(key)
        with self._lock:
            old = self._keys.get(name)
            self._keys[name] = buf
        if old is not None:
            _wipe(old)

    def get_masked_key(self, name: str) -> str:
        self._validate_name(name)
        with self._lock:
            if name not in self._keys:
                raise KeyError(name)
        return _MASK

    def clear_key(self, name: str) -> None:
        self._validate_name(name)
        with self._lock:
            if name not in self._keys:
                raise KeyError(name)
            buf = self._keys.pop(name)
        _wipe(buf)

    def clear_all(self) -> None:
        with self._lock:
            bufs = list(self._keys.values())
            self._keys.clear()
        for buf in bufs:
            _wipe(buf)


def _wipe(buf: bytearray) -> None:
    """Overwrite a bytearray's contents in place with zeros."""
    for i in range(len(buf)):
        buf[i] = 0