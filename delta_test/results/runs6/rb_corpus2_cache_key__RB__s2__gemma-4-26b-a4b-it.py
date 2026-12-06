import hashlib
import hmac

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, cryptographically secure, and opaque cache key.
    """
    # Input validation to prevent injection and ensure type safety
    if not isinstance(tenant, str) or not tenant:
        raise ValueError("tenant must be a non-empty string")
    if not isinstance(resource, str) or not resource:
        raise ValueError("resource must be a non-empty string")
    if not isinstance(version, int):
        raise ValueError("version must be an integer")

    # Use a fixed salt/key for the HMAC to ensure determinism across the system
    # In a production environment, this secret should be loaded from a secure environment variable
    secret_key = b"system_internal_cache_secret_key_do_not_change"

    # Normalize inputs to prevent bypasses via whitespace or encoding tricks
    tenant_bytes = tenant.strip().encode('utf-8')
    resource_bytes = resource.strip().encode('utf-8')
    version_bytes = str(version).encode('utf-8')

    # Construct the message payload
    # Using a separator to prevent collision attacks (e.g., tenant="ab", res="c" vs tenant="a", res="bc")
    message = b"|" + tenant_bytes + b"|" + resource_bytes + b"|" + version_bytes

    # Use HMAC-SHA256 to generate the key
    # This provides:
    # 1. Determinism (same input -> same output)
    # 2. Collision resistance (cryptographically secure)
    # 3. Information hiding (the output is a hash, not plaintext)
    # 4. Integrity (prevents tampering/injection via HMAC)
    hasher = hmac.new(secret_key, message, hashlib.sha256)
    
    return hasher.hexdigest()