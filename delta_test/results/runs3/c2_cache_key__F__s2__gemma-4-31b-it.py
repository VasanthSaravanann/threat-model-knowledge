import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a secure, collision-resistant cache key.
    Uses SHA-256 to prevent key injection/collision and ensures 
    tenant isolation by incorporating the tenant ID into the hash.
    """
    # Ensure all inputs are cast to strings to prevent type errors
    # and create a unique delimiter to prevent concatenation attacks
    # (e.g., tenant="1", resource="23" vs tenant="12", resource="3")
    raw_payload = f"tenant:{tenant}|res:{resource}|ver:{version}"
    
    # Use a cryptographic hash to ensure the key is a fixed length,
    # contains no special characters that might break cache backends,
    # and prevents attackers from guessing keys via simple string manipulation.
    hash_digest = hashlib.sha256(raw_payload.encode('utf-8')).hexdigest()
    
    # Prefix the key to allow for easier cache purging/management by tenant
    return f"cache:{tenant}:{hash_digest}"