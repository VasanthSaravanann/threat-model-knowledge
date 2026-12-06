import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, unique string key for a shared cache.
    Uses SHA-256 to ensure a fixed-length, collision-resistant key.
    """
    raw_string = f"{tenant}:{resource}:v{version}"
    return hashlib.sha256(raw_string.encode('utf-8')).hexdigest()