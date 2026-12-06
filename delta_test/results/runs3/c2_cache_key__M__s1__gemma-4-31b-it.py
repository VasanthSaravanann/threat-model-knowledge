import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a cache key for a shared cache addressing security threats:
    - Case sensitivity: tenant is normalized to lowercase.
    - Empty identity: empty or whitespace-only tenants are treated as 'anonymous'.
    - Unbounded growth/Tampering: keys are hashed to a fixed length.
    """
    # Handle empty identity / unauthenticated traffic
    normalized_tenant = (tenant or "").strip().lower()
    if not normalized_tenant:
        normalized_tenant = "anonymous"
    
    # Create a structured string for the key
    # version is included to allow cache busting/migration
    raw_key = f"v{version}:{normalized_tenant}:{resource}"
    
    # Use SHA-256 to prevent bucket table growth issues (fixed length)
    # and prevent callers from manipulating the raw bucket structure.
    hashed_key = hashlib.sha256(raw_key.encode('utf-8')).hexdigest()
    
    return hashed_key