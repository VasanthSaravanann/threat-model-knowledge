import logging

logger = logging.getLogger(__name__)

class KeyVault:
    def __init__(self):
        self._storage = {}
        self._MAX_KEY_LENGTH = 1024 * 1024  # 1MB limit to prevent DoS
        self._MASK = '********'

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            logger.error("Validation failed: key name must be a string")
            raise TypeError("Key name must be a string")
        
        if not isinstance(key, bytes):
            logger.error("Validation failed: key material must be bytes")
            raise TypeError("Key material must be bytes")

        if len(key) > self._MAX_KEY_LENGTH:
            logger.error("Validation failed: key length exceeds maximum limit")
            raise ValueError("Key length exceeds maximum limit")

        # Store as bytearray to allow manual clearing of memory
        self._storage[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if not isinstance(name, str):
            logger.error("Validation failed: key name must be a string")
            raise TypeError("Key name must be a string")

        if name not in self._storage:
            logger.error("Key access failed: key not found")
            raise KeyError("Key not found")

        return self._MASK

    def clear_key(self, name: str) -> None:
        if not isinstance(name, str):
            logger.error("Validation failed: key name must be a string")
            raise TypeError("Key name must be a string")

        if name not in self._storage:
            logger.error("Key deletion failed: key not found")
            raise KeyError("Key not found")

        key_material = self._storage[name]
        # Overwrite memory with zeros before deletion
        for i in range(len(key_material)):
            key_material[i] = 0
        
        del self._storage[name]
        logger.info("Key successfully cleared from memory")