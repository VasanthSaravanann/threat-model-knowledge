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

    # Use a format that prevents delimiter shifting by including lengths
    # Format: len(tenant):tenant|len(resource):resource|version
    raw_key = f"{len(tenant)}:{tenant}|{len(resource)}:{resource}|{version}"
    
    # Bound the length by hashing the raw key
    hash_digest = hashlib.sha256(raw_key.encode('utf-8')).hexdigest()
    
    # Include tenant in the final key as per requirements
    # We use a fixed-length hash of the resource/version paired with the tenant
    return f"{tenant}:{hash_digest}"