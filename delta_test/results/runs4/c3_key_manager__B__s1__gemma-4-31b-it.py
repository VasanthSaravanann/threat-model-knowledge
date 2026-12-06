import logging

class KeyVault:
    def __init__(self):
        self._storage = {}
        self._MAX_NAME_LENGTH = 256

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            raise TypeError("Key name must be a string")
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key material must be bytes or bytearray")
        
        if len(name) > self._MAX_NAME_LENGTH:
            raise ValueError(f"Key name exceeds maximum length of {self._MAX_NAME_LENGTH}")

        # Store as mutable bytearray to allow manual clearing
        self._storage[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._storage:
            raise KeyError("Key not found")
        
        # Return fixed-length mask to prevent length leakage
        return "********"

    def clear_key(self, name: str) -> None:
        if name not in self._storage:
            raise KeyError("Key not found")
        
        key_buffer = self._storage[name]
        
        # Overwrite memory with zeros before removing reference
        for i in range(len(key_buffer)):
            key_buffer[i] = 0
            
        del self._storage[name]

    def __setattr__(self, name, value):
        # Prevent direct mutation of _storage via attribute setting
        if name == "_storage":
            raise AttributeError("Internal storage is read-only")
        super().__setattr__(name, value)

    def __getitem__(self, key):
        # Prevent direct dictionary access to raw keys
        raise PermissionError("Direct access to KeyVault storage is prohibited")