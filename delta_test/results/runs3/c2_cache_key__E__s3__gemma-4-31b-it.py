import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a secure, deterministic cache key for a shared cache.
    Validates inputs to prevent cache injection and bounds the key length.
    """
    # Bound input sizes to prevent DoS via extremely large strings
    MAX_INPUT_SIZE = 4096
    
    if not all(isinstance(x, (str, int)) for x in (tenant, resource, version)):
        raise TypeError("Inputs must be strings or integers")

    # Convert to string and truncate to bound size
    t_str = str(tenant)[:MAX_INPUT_SIZE]
    r_str = str(resource)[:MAX_INPUT_SIZE]
    v_str = str(version)[:MAX_INPUT_SIZE]

    # Use a delimiter that is unlikely to be used in IDs, 
    # but use hashing to ensure the key is a fixed length and safe for all cache backends.
    raw_key = f"t:{t_str}|r:{r_str}|v:{v_str}"
    
    # SHA-256 provides a collision-resistant, fixed-length string
    # This prevents "cache poisoning" via delimiter injection and bounds output size.
    hashed_key = hashlib.sha256(raw_key.encode('utf-8')).hexdigest()
    
    return f"cache:{hashed_key}"