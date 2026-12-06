import secrets

class KeyVault:
    def __init__(self):
        self._storage = {}

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key material must be bytes or bytearray")
        
        # Store as mutable bytearray to allow manual clearing
        self._storage[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._storage:
            raise KeyError(f"Key '{name}' not found")
        
        # Fixed-length mask to prevent length leakage
        return '********'

    def clear_key(self, name: str) -> None:
        if name not in self._storage:
            raise KeyError(f"Key '{name}' not found")
        
        key_buffer = self._storage[name]
        
        # Explicitly overwrite the memory with zeros
        for i in range(len(key_buffer)):
            key_buffer[i] = 0
            
        del self._storage[name]