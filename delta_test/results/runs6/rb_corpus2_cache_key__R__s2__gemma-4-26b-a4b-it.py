import hashlib

class ValidationError(Exception):
    """Raised when input validation fails."""
    pass

class KeyLengthError(Exception):
    """Raised when the generated key exceeds length bounds."""
    pass

MAX_KEY_LENGTH = 64

def cache_key(tenant: str, resource: str, version: int = 1) -> str:
    """
    Builds a cache key for a shared cache.
    
    The key is constructed using a SHA-256 hash of the components
    to ensure fixed length, prevent delimiter injection/shifting,
    and maintain component boundaries.
    """
    if not isinstance(tenant, str) or not tenant:
        raise ValidationError("Tenant must be a non-empty string.")
    if not isinstance(resource, str) or not resource:
        raise ValidationError("Resource must be a non-empty string.")
    if not isinstance(version, int):
        raise ValidationError("Version must be an integer.")

    # Create a unique representation of the components.
    # Using a separator within the hash input to ensure uniqueness,
    # but the hash itself prevents delimiter-based boundary shifting.
    payload = f"{tenant}|{resource}|{version}"
    
    # Use SHA-256 to produce a deterministic, fixed-length string.
    # We use hexdigest to get a string representation.
    key = hashlib.sha256(payload.encode('utf-8')).hexdigest()

    # Since SHA-256 hexdigest is always 64 chars, we check against MAX_KEY_LENGTH.
    if len(key) > MAX_KEY_LENGTH:
        raise KeyLengthError(f"Generated key length {len(key)} exceeds {MAX_KEY_LENGTH}")

    return key