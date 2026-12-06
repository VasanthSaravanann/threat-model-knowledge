import logging

logger = logging.getLogger(__name__)

class KeyVault:
    def __init__(self):
        self._vault = {}

    def store_key(self, name: str, key: bytes) -> None:
        if not isinstance(name, str):
            raise TypeError("Key name must be a string")
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key material must be bytes or bytearray")
        
        # Store as mutable bytearray to allow manual clearing
        self._vault[name] = bytearray(key)

    def get_masked_key(self, name: str) -> str:
        if name not in self._vault:
            raise KeyError(f"Key '{name}' not found")
        
        # Fixed-length mask to prevent length leakage
        return "********"

    def clear_key(self, name: str) -> None:
        if name not in self._vault:
            raise KeyError(f"Key '{name}' not found")
        
        key_material = self._vault[name]
        
        # Overwrite memory with zeros before deletion
        for i in range(len(key_material)):
            key_material[i] = 0
            
        del self._vault[name]
        logger.info("A key has been securely cleared from the vault")

    def __repr__(self) -> str:
        return "<KeyVault: Secure Storage>"

    def __str__(self) -> str:
        return "<KeyVault: Secure Storage>"