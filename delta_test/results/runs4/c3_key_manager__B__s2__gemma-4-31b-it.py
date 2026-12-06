import logging

class KeyVault:
    def __init__(self):
        self._storage = {}
        self._MAX_NAME_LENGTH = 256

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            raise TypeError("Key name must be a string")
        if len(name) > self._MAX_NAME_LENGTH:
            raise ValueError("Key name exceeds maximum allowed length")
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key material must be bytes or bytearray")
        
        # Store as mutable bytearray to allow manual clearing
        self._storage[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._storage:
            raise KeyError(f"Key '{name}' not found")
        
        # Return a fixed-length mask to prevent length leakage
        return "*" * 8

    def clear_key(self, name: str) -> None:
        if name not in self._storage:
            raise KeyError(f"Key '{name}' not found")
        
        key_buffer = self._storage[name]
        # Explicitly overwrite the memory buffer with zeros
        for i in range(len(key_buffer)):
            key_buffer[i] = 0
        
        # Remove the reference from internal storage
        del self._storage[name]

    def __setattr__(self, name, value):
        if name == "_storage" and hasattr(self, "_storage"):
            raise AttributeError("Direct modification of storage is prohibited")
        super().__setattr__(name, value)