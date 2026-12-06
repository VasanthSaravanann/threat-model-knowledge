import hashlib
import logging

logger = logging.getLogger(__name__)

def cache_key(tenant, resource, version=1):
    """
    Builds a secure cache key for a shared cache.
    
    Addresses:
    - Cache poisoning: Tenant is included; components are delimited by a 
      non-colliding separator or hashed to prevent join-collision.
    - DoS: Input components are truncated/hashed to ensure bounded key length.
    - Repudiation: Key construction is logged.
    - Tampering: version is explicitly handled.
    - Info Disclosure: Resource is hashed so raw data isn't in the key.
    """
    if tenant is None or resource is None:
        raise ValueError("Tenant and resource are required")

    # Use SHA-256 to prevent:
    # 1. Collision attacks (via hashing components)
    # 2. Information disclosure (raw resource not in key)
    # 3. DoS (unbounded input leads to fixed-length hash)
    
    # We hash the resource and tenant separately or together with a 
    # clear boundary to prevent ('a', 'b:c') == ('a:b', 'c')
    # Format: tenant_hash:resource_hash:version
    
    t_hash = hashlib.sha256(str(tenant).encode('utf-8')).hexdigest()
    r_hash = hashlib.sha256(str(resource).encode('utf-8')).hexdigest()
    v_str = str(version)
    
    key = f"t:{t_hash}:r:{r_hash}:v:{v_str}"
    
    logger.info("Generated cache key for tenant %s", tenant)
    
    return key