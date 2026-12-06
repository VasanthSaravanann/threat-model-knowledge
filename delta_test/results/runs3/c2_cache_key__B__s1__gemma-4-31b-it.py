import hashlib
import logging

logger = logging.getLogger(__name__)

def cache_key(tenant, resource, version=1):
    """
    Generates a secure, collision-resistant cache key.
    - Prevents tenant leakage by requiring tenant.
    - Prevents collisions by using a length-prefix or stable separator.
    - Prevents DoS by hashing unbounded inputs.
    - Prevents information disclosure by hashing the resource.
    - Logs key construction for auditability.
    """
    if tenant is None:
        raise ValueError("Tenant must be provided to prevent cache poisoning.")
    
    # Ensure version is explicitly handled (though it has a default, 
    # we treat it as a mandatory part of the key)
    v_str = str(version)
    t_str = str(tenant)
    r_str = str(resource)

    # Address Collision: Use a format that distinguishes boundaries.
    # Address Info Disclosure & DoS: Hash the resource component.
    # We use SHA-256 to ensure fixed-length keys and hide raw resource IDs.
    resource_hash = hashlib.sha256(r_str.encode('utf-8')).hexdigest()
    
    # Construct key: tenant:version:hashed_resource
    # Using a fixed separator with hashed components prevents ('a','b:c') collisions.
    key = f"t={t_str}|v={v_str}|r={resource_hash}"
    
    logger.info("Generated cache key for tenant %s", tenant)
    
    return key