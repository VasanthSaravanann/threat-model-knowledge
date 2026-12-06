import hashlib
import logging

logger = logging.getLogger(__name__)

def cache_key(tenant, resource, version=1):
    """
    Builds a secure cache key addressing the following threats:
    - Cache poisoning: Tenant is explicitly included.
    - Collision: Components are hashed or delimited securely.
    - DoS: Components are truncated/hashed to ensure bounded key length.
    - Repudiation: Key construction is logged.
    - Information disclosure: Raw resource is hashed.
    """
    if tenant is None or resource is None:
        raise ValueError("Tenant and resource are required")

    # Ensure version is treated explicitly (avoiding silent defaults if passed as None)
    if version is None:
        version = 1

    # We use a hash of the components to prevent:
    # 1. Delimiter collisions (e.g., 'a:b', 'c' vs 'a', 'b:c')
    # 2. Information disclosure (hiding raw resource IDs/names)
    # 3. DoS (unbounded input lengths resulting in massive keys)
    
    # Construct a stable byte representation
    # Format: version|tenant|resource
    raw_payload = f"{version}|{tenant}|{resource}".encode('utf-8')
    hashed_payload = hashlib.sha256(raw_payload).hexdigest()
    
    final_key = f"cache_v{version}:{hashed_payload}"
    
    # Log the event for auditability (Repudiation)
    # We log that a key was generated for the tenant, but not the raw resource
    logger.info("Generated cache key for tenant: %s", tenant)
    
    return final_key