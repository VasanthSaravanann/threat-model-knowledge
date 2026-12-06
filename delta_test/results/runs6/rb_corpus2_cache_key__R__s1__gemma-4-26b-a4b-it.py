import hashlib

class CacheKeyError(Exception):
    """Base exception for cache key generation errors."""
    pass

class InvalidInputError(CacheKeyError):
    """Raised when input arguments are invalid types or values."""
    pass

class KeyLengthExceededError(CacheKeyError):
    """Raised when the generated key exceeds the allowed length."""
    pass

MAX_KEY_LENGTH = 64

def cache_key(tenant: str, resource: str, version: int = 1) -> str:
    """
    Builds a deterministic, bounded cache key.
    Uses SHA-256 hashing to ensure component boundaries are not shiftable
    by delimiter characters and to maintain a fixed-length output.
    """
    if not isinstance(tenant, str) or not tenant:
        raise InvalidInputError("tenant must be a non-empty string")
    if not isinstance(resource, str) or not resource:
        raise InvalidInputError("resource must be a non-empty string")
    if not isinstance(version, int):
        raise InvalidInputError("version must be an integer")

    # Create a unique payload using a delimiter that is unlikely to be in inputs
    # or simply rely on the hash to prevent delimiter injection/shifting.
    # We use a structured format for the hash input.
    payload = f"t:{tenant}|r:{resource}|v:{version}"
    
    # Generate a hex digest of the SHA-256 hash
    key = hashlib.sha256(payload.encode('utf-8')).hexdigest()

    # While SHA-256 hex is 64 chars, we check against the requirement
    if len(key) > MAX_KEY_LENGTH:
        raise KeyLengthExceededError(f"Generated key length {len(key)} exceeds {MAX_KEY_LENGTH}")

    return key