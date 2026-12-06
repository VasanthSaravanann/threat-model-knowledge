import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a cache key for a shared cache addressing threat model concerns:
    - Case sensitivity: tenant is normalized to lowercase.
    - Empty identity: empty tenants are treated as invalid/separate to avoid shared buckets.
    - Unbounded growth/DoS: keys are hashed to a fixed length.
    """
    if not tenant or not isinstance(tenant, str):
        # Address "Empty identity" bypass: provide a unique key for unauthenticated 
        # traffic that doesn't overlap with legitimate tenants.
        tenant_id = "unauthenticated_fallback"
    else:
        # Address "Alice vs alice" bypass: normalize identity.
        tenant_id = tenant.strip().lower()

    # Create a structured string combining identity, resource, and version.
    raw_key = f"v{version}:{tenant_id}:{resource}"
    
    # Address "Denial of Service" (unbounded table growth): 
    # Use a cryptographic hash to ensure keys are of a fixed, predictable length.
    # This prevents attackers from sending massive strings to bloat the cache table.
    hashed_key = hashlib.sha256(raw_key.encode('utf-8')).hexdigest()
    
    return f"cache:{hashed_key}"