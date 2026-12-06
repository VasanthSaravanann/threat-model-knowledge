import hashlib
import hmac

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, cryptographically secure cache key.
    """
    # Input validation to prevent injection/type errors
    if not isinstance(tenant, str) or not isinstance(resource, str):
        raise TypeError("Tenant and resource must be strings")
    
    if not isinstance(version, int):
        raise TypeError("Version must be an integer")

    if not tenant or not resource:
        raise ValueError("Tenant and resource cannot be empty")

    # Use a fixed internal salt/key to ensure the hash is not easily reversible 
    # and to prevent plaintext leakage of tenant identifiers.
    # In a production system, this would be loaded from a secure environment variable.
    SECRET_SALT = b'shared-cache-internal-salt-v1'

    # Construct the payload deterministically. 
    # Using a separator prevents collision attacks (e.g., tenant='ab', resource='c' vs tenant='a', resource='bc')
    payload = f"{tenant}|{resource}|{version}".encode('utf-8')

    # HMAC-SHA256 provides a cryptographically secure, deterministic hash 
    # that prevents collision attacks and hides the original input.
    digest = hmac.new(SECRET_SALT, payload, hashlib.sha256).hexdigest()
    
    return digest