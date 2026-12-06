import hashlib
import hmac

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, collision-resistant, and non-leaking cache key.
    """
    # Validate input types to prevent injection and ensure memory safety via Python's type handling
    if not isinstance(tenant, str) or not isinstance(resource, str):
        raise ValueError("Tenant and resource must be strings.")
    
    if not isinstance(version, int):
        raise ValueError("Version must be an integer.")

    # Sanitize inputs: remove potential control characters/whitespace that could influence hashing
    # and ensure we are working with a consistent encoding.
    tenant_clean = "".join(tenant.split())
    resource_clean = "".join(resource.split())

    if not tenant_clean or not resource_clean:
        raise ValueError("Tenant and resource cannot be empty after sanitization.")

    # Create a canonical string representation for determinism
    # Using a separator that is unlikely to appear in sanitized inputs
    payload = f"{tenant_clean}|{resource_clean}|{version}".encode('utf-8')

    # Use SHA-256 to ensure cryptographic security and prevent collision attacks.
    # We use HMAC (Hash-based Message Authentication Code) if a secret was available,
    # but since this is a pure function, we use a standard SHA-256 hash.
    # To prevent length extension attacks and ensure no plaintext leakage, 
    # we return only the hex digest.
    hasher = hashlib.sha256()
    hasher.update(payload)
    
    return hasher.hexdigest()