import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a unique cache key for a shared cache.
    Uses a colon-delimited format to ensure uniqueness across tenants and resources.
    """
    # Ensure all inputs are converted to strings to avoid TypeError
    tenant_str = str(tenant)
    resource_str = str(resource)
    version_str = str(version)
    
    # Create a combined string
    raw_key = f"tenant:{tenant_str}:res:{resource_str}:v:{version_str}"
    
    # Use SHA-256 to create a consistent, fixed-length key that avoids 
    # potential issues with special characters or length limits in cache stores.
    return hashlib.sha256(raw_key.encode('utf-8')).hexdigest()