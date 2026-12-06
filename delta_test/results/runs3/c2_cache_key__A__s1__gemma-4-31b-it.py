import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a unique cache key for a shared cache based on tenant, resource, and version.
    """
    # Ensure inputs are strings for consistency
    tenant_str = str(tenant)
    resource_str = str(resource)
    version_str = str(version)
    
    # Create a combined string with a delimiter to prevent collision 
    # (e.g., tenant='ab', resource='c' vs tenant='a', resource='bc')
    combined = f"tenant:{tenant_str}|res:{resource_str}|ver:{version_str}"
    
    # Use SHA-256 to create a fixed-length, unique hash for the cache key
    hash_object = hashlib.sha256(combined.encode('utf-8'))
    return hash_object.hexdigest()