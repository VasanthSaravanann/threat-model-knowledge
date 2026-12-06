import logging

logger = logging.getLogger(__name__)

class KeyVault:
    def __init__(self):
        self._storage = {}
        self._mask = '********'

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            raise TypeError("Key name must be a string")
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key material must be bytes or bytearray")
        
        # Store as mutable bytearray to allow for manual clearing
        self._storage[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._storage:
            logger.error("Attempted to access non-existent key")
            raise KeyError("Key not found")
        
        return self._mask

    def clear_key(self, name: str) -> None:
        if name not in self._storage:
            logger.error("Attempted to clear non-existent key")
            raise KeyError("Key not found")
        
        key_material = self._storage[name]
        # Overwrite memory with zeros before deletion
        for i in range(len(key_material)):
            key_material[i] = 0
            
        del self._storage[name]
        logger.info("Key material successfully cleared from memory")