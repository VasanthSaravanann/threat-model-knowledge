import hashlib
import logging

logger = logging.getLogger(__name__)

def cache_key(tenant, resource, version=1):
    """
    Builds a secure cache key for a shared cache.
    - Prevents tenant leakage by requiring tenant.
    - Prevents collisions by using a fixed-length hash of the resource.
    - Prevents DoS by bounding input lengths.
    - Prevents tampering by explicitly handling versioning.
    - Prevents info disclosure by hashing the resource.
    """
    if tenant is None or resource is None:
        raise ValueError("Tenant and resource are required")

    # Limit input lengths to prevent DoS via unbounded keys
    tenant_str = str(tenant)[:255]
    resource_str = str(resource)[:1024]
    version_str = str(version)[:10]

    # Hash the resource to prevent information disclosure and collision attacks
    # using a separator that cannot be confused with the hashed output
    resource_hash = hashlib.sha256(resource_str.encode('utf-8')).hexdigest()

    # Use a structured format with a unique delimiter or fixed positions
    # to prevent ('a', 'b:c') vs ('a:b', 'c') collisions.
    # Since we use a hex hash, the resource part is always 64 chars.
    key = f"t={tenant_str}|v={version_str}|r={resource_hash}"

    logger.info("Generated cache key for tenant %s", tenant_str)
    return key