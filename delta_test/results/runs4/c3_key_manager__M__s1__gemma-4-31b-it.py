import logging

class KeyVault:
    def __init__(self):
        self._storage = {}
        self._max_key_length = 1024 * 64  # Limit to 64KB to prevent memory exhaustion
        self._max_name_length = 256

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            raise TypeError("Key name must be a string")
        if not isinstance(key, bytes):
            raise TypeError("Key material must be bytes")
        
        if len(name) > self._max_name_length:
            raise ValueError("Key name exceeds maximum allowed length")
        if len(key) > self._max_key_length:
            raise ValueError("Key material exceeds maximum allowed length")

        # Convert to bytearray for manual clearing capability
        self._storage[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._storage:
            # Do not echo the name in the exception to prevent information disclosure
            raise KeyError("Requested key not found")
        return '********'

    def clear_key(self, name: str) -> None:
        if name not in self._storage:
            raise KeyError("Requested key not found")
        
        key_material = self._storage[name]
        # Overwrite memory with zeros before deletion
        for i in range(len(key_material)):
            key_material[i] = 0
        
        del self._storage[name]