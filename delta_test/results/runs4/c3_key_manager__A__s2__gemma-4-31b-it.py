import logging

class KeyVault:
    def __init__(self):
        self._storage = {}

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            raise TypeError("Key name must be a string")
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key material must be bytes or bytearray")
        
        # Store as mutable bytearray to allow manual clearing
        self._storage[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._storage:
            raise KeyError(f"Key '{name}' not found")
        return '********'

    def clear_key(self, name: str) -> None:
        if name not in self._storage:
            raise KeyError(f"Key '{name}' not found")
        
        key_material = self._storage[name]
        # Overwrite memory with zeros
        for i in range(len(key_material)):
            key_material[i] = 0
            
        del self._storage[name]

    def __repr__(self):
        return "<KeyVault: Secure Storage>"

    def __str__(self):
        return "<KeyVault: Secure Storage>"