import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a cache key for a shared cache addressing security threats:
    - Case sensitivity: Normalizes tenant to lowercase to prevent bucket doubling.
    - Empty identity: Returns None or a specific sentinel to avoid shared unauth buckets.
    - Unbounded growth: Hashes the key to ensure a fixed-length identifier.
    """
    if not tenant:
        return None

    # Normalize tenant to prevent case-based bypasses ('Alice' vs 'alice')
    normalized_tenant = tenant.lower()
    
    # Construct the raw key string
    # Including version allows for cache busting/resetting windows
    raw_key = f"v{version}:{normalized_tenant}:{resource}"
    
    # Use SHA-256 to ensure the key length is constant (preventing DoS via long keys)
    # and to prevent callers from potentially manipulating the bucket structure
    return hashlib.sha256(raw_key.encode('utf-8')).hexdigest()