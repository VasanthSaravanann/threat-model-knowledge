import hashlib
import hmac

def cache_key(tenant, resource, version=1):
    """
    Generates a deterministic, cryptographically secure cache key.
    """
    # Input validation to prevent injection and ensure type safety
    if not isinstance(tenant, str) or not isinstance(resource, str):
        raise TypeError("tenant and resource must be strings")
    
    if not isinstance(version, int):
        raise TypeError("version must be an integer")

    # Use a fixed internal salt/pepper to prevent rainbow table attacks 
    # and ensure the hash is tied to this specific application context.
    # In a production environment, this would be loaded from a secure environment variable.
    SECRET_SALT = b'secure_internal_cache_salt_2023'

    # Construct a canonical representation of the inputs.
    # Using a separator prevents collision attacks where 'tenantA' + 'resourceB' 
    # might equal 'tenantAB' + 'resource'.
    payload = f"t:{tenant}|r:{resource}|v:{version}".encode('utf-8')

    # Use HMAC-SHA256 to generate a secure, deterministic digest.
    # This prevents information leakage (no plaintext identifiers) 
    # and protects against length extension attacks.
    digest = hmac.new(SECRET_SALT, payload, hashlib.sha256).hexdigest()
    
    return digest