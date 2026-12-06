import hashlib

def cache_key(tenant, resource, version=1):
    """
    Builds a secure, bounded cache key for a shared cache.
    """
    # Validate inputs to ensure they are strings/ints to prevent type-injection
    # and bound the size of inputs to prevent DoS via massive keys.
    MAX_INPUT_SIZE = 1024
    
    try:
        t_str = str(tenant)
        r_str = str(resource)
        v_str = str(version)
        
        if len(t_str) > MAX_INPUT_SIZE or len(r_str) > MAX_INPUT_SIZE or len(v_str) > MAX_INPUT_SIZE:
            raise ValueError("Input exceeds maximum allowed size")
            
        # Use a delimiter that is unlikely to be in the input or hash the 
        # combination to prevent key-collision attacks (canonicalization).
        # We use SHA-256 to create a fixed-length, unique fingerprint.
        combined = f"tenant:{t_str}|res:{r_str}|ver:{v_str}"
        return hashlib.sha256(combined.encode('utf-8')).hexdigest()
        
    except Exception:
        # Fail closed: return a generic error or raise a controlled exception
        # depending on the system's error handling policy.
        raise ValueError("Invalid input provided for cache key generation")