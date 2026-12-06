import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a secure, collision-resistant cache key for a shared cache.
    
    To prevent Cache Key Injection and Tenant Cross-Talk, we use a 
    delimiter-based structure combined with a cryptographic hash of the 
    resource identifier. This ensures that resource names containing 
    delimiters cannot be used to spoof other tenants or resources.
    """
    # Ensure inputs are strings for consistent hashing
    tenant_str = str(tenant)
    resource_str = str(resource)
    version_str = str(version)
    
    # Use SHA-256 to hash the resource to prevent injection attacks 
    # where a resource name might contain the delimiter ':'
    resource_hash = hashlib.sha256(resource_str.encode('utf-8')).hexdigest()
    
    # Construct the key using a strict format: tenant:version:resource_hash
    # This prevents a tenant from accessing another tenant's data by 
    # manipulating the resource string.
    return f"{tenant_str}:{version_str}:{resource_hash}"