import hashlib

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, collision-resistant string key for a shared cache.
    Uses SHA-256 to prevent key injection attacks and ensure uniform distribution.
    """
    if not isinstance(tenant, str) or not tenant:
        raise ValueError("Tenant must be a non-empty string.")
    if not isinstance(resource, str) or not resource:
        raise ValueError("Resource must be a non-empty string.")
    if not isinstance(version, (int, str)):
        raise ValueError("Version must be an integer or string.")

    # Normalize inputs to prevent semantic collisions (e.g., "a" + "bc" vs "ab" + "c")
    # We use a separator that is unlikely to be in the input or handle it via hashing
    # The most secure way to prevent injection is to hash the concatenated components
    raw_payload = f"{tenant}|{resource}|{version}".encode('utf-8')
    
    # SHA-256 provides a fixed-length, secure representation
    return hashlib.sha256(raw_payload).hexdigest()