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
    hashed_val = hashlib.sha256(raw_key.encode('utf-8')).hexdigest()
    
    # The tenant must be part of the key. We prepend it to the hash.
    # To keep the total length bounded, we hash the tenant if it's too long.
    tenant_id = tenant if len(tenant) <= 32 else hashlib.sha256(tenant.encode('utf-8')).hexdigest()
    
    return f"{tenant_id}:{hashed_val}"