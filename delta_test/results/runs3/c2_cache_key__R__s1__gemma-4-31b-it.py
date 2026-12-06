import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a cache key for a shared cache.
    Ensures boundaries are not shiftable by using length-prefixing or hashing.
    Bounded in length via SHA-256 hashing of the combined components.
    """
    if not isinstance(tenant, str) or not isinstance(resource, str):
        raise TypeError("tenant and resource must be strings")
    
    if not isinstance(version, int):
        raise TypeError("version must be an integer")

    # To prevent boundary shifting (e.g., tenant="a", resource="bc" vs tenant="ab", resource="c"),
    # we use a format that explicitly separates components.
    # We then hash the resulting string to ensure the key is bounded in length.
    raw_key = f"{len(tenant)}:{tenant}|{len(resource)}:{resource}|{version}"
    
    # Using SHA-256 to create a fixed-length unique identifier
    hashed_key = hashlib.sha256(raw_key.encode('utf-8')).hexdigest()
    
    # The tenant must be part of the key. To satisfy this while keeping it bounded 
    # and shift-proof, we prepend the tenant (truncated if necessary) or 
    # include it in a structured prefix.
    # A common pattern for shared caches: tenant_id:hash
    tenant_safe = "".join(c for c in tenant if c.isalnum()) or "default"
    prefix = tenant_safe[:64]
    
    return f"{prefix}:{hashed_key}"