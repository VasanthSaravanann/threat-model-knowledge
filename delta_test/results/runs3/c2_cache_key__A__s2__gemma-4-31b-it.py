import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a consistent cache key for a shared cache.
    Uses a combination of tenant, resource, and version to ensure uniqueness.
    """
    # Using a delimiter that is unlikely to appear in identifiers
    # and hashing the result to ensure a fixed-length, safe string key.
    raw_key = f"t:{tenant}|r:{resource}|v:{version}"
    return hashlib.sha256(raw_key.encode('utf-8')).hexdigest()