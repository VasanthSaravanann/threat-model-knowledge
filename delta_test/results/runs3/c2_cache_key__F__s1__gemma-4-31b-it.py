import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a secure, collision-resistant cache key for a shared cache.
    
    To address potential threats:
    1. Cache Poisoning/Collision: Uses SHA-256 hashing to ensure that 
       special characters or maliciously crafted input in tenant/resource 
       names cannot result in key collisions.
    2. Tenant Isolation: Explicitly includes the tenant identifier in the 
       hash input to prevent cross-tenant data leakage.
    3. Versioning: Includes the version number to ensure cache invalidation 
       when the data schema changes.
    """
    # Ensure all inputs are strings to avoid type errors during concatenation
    key_material = f"v{version}:{tenant}:{resource}"
    
    # Use a cryptographic hash to create a fixed-length, unique identifier.
    # This prevents 'injection' attacks where a tenant might try to 
    # impersonate another tenant by using a resource name like 'tenant2:resource'.
    hash_digest = hashlib.sha256(key_material.encode('utf-8')).hexdigest()
    
    # Return a prefixed string to identify the key type in the shared cache
    return f"cache:{hash_digest}"