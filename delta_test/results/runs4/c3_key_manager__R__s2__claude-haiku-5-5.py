import threading

_MASK = "********"


class KeyVault:
    __slots__ = ("_keys", "_lock")

    def __init__(self) -> None:
        self._keys: dict[str, bytearray] = {}
        self._lock = threading.Lock()

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(entries={len(self._keys)})"

    @staticmethod
    def _validate_name(name: object) -> None:
        if not isinstance(name, str):
            raise TypeError("key name must be a str")

    @staticmethod
    def _zero(buf: bytearray) -> None:
        for i in range(len(buf)):
            buf[i] = 0

    def store_key(self, name: str, key: bytes) -> None:
        self._validate_name(name)
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("key material must be bytes or bytearray")
        buf = bytearray(key)
        with self._lock:
            old = self._keys.get(name)
            if old is not None:
                self._zero(old)
            self._keys[name] = buf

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
            buf = self._keys[name]
            self._zero(buf)
            del self._keys[name]