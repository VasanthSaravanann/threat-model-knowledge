import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, collision-resistant cache key.
    """
    # Create a structured string to ensure uniqueness across different input types
    # Using a delimiter that is unlikely to be in the inputs
    raw_key = f"t:{tenant}|r:{resource}|v:{version}"
    
    # Use SHA-256 to produce a fixed-length, uniform string
    return hashlib.sha256(raw_key.encode('utf-8')).hexdigest()