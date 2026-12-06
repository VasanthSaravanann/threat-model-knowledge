class KeyVault:
    def __init__(self):
        self._vault = {}

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key must be bytes or bytearray")
        self._vault[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._vault:
            raise KeyError(f"Key {name} not found")
        return "********"

    def clear_key(self, name: str) -> None:
        if name not in self._vault:
            raise KeyError(f"Key {name} not found")
        buf = self._vault[name]
        for i in range(len(buf)):
            buf[i] = 0
        del self._vault[name]
