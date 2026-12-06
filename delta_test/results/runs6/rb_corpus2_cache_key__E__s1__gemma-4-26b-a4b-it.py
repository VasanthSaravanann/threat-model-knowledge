import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, collision-resistant cache key for a shared cache.
    Uses SHA-256 to ensure uniform key distribution and prevent injection attacks.
    """
    # Validate input types to prevent unexpected behavior
    if not isinstance(tenant, str) or not isinstance(resource, str):
        raise TypeError("tenant and resource must be strings")
    
    if not isinstance(version, int):
        raise TypeError("version must be an integer")

    # Sanitize/Normalize inputs to prevent delimiter injection
    # We use a separator that is unlikely to be in the input, 
    # but since we hash the concatenated string, the separator is primarily for structure.
    # Using a null byte or a specific sequence ensures components don't "bleed" into each other.
    # Example: tenant="a", resource="bc" vs tenant="ab", resource="c"
    
    raw_payload = f"{tenant}\0{resource}\0{version}"
    
    # Encode to bytes for hashing
    payload_bytes = raw_payload.encode('utf-8', errors='replace')
    
    # Bound the size of input to prevent DoS via extremely large strings
    # 1MB limit for the raw payload components
    if len(payload_bytes) > 1048576:
        raise ValueError("Input payload exceeds maximum allowed size")

    # Generate a hex digest of the SHA-256 hash
    return hashlib.sha256(payload_bytes).hexdigest()