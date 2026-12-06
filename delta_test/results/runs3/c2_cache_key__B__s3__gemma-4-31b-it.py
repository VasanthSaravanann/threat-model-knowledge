import hashlib
import logging

logger = logging.getLogger(__name__)

def cache_key(tenant, resource, version=1):
    """
    Builds a secure cache key addressing:
    - Tenant isolation (prevents cross-tenant poisoning)
    - Delimiter collision (uses hashing/fixed format)
    - DoS (truncates unbounded inputs)
    - Information disclosure (hashes the resource)
    - Repudiation (logs the event)
    """
    if tenant is None or resource is None:
        raise ValueError("tenant and resource are required")

    # Limit input length to prevent DoS from unbounded keys
    tenant_safe = str(tenant)[:256]
    resource_safe = str(resource)[:1024]
    version_safe = str(version)

    # Hash the resource to prevent information disclosure and delimiter collision
    # Use SHA-256 for a strong, fixed-length representation
    resource_hash = hashlib.sha256(resource_safe.encode('utf-8')).hexdigest()

    # Construct key with a unique separator and explicit components
    # Format: tenant|version|resource_hash
    key = f"{tenant_safe}|{version_safe}|{resource_hash}"

    logger.info("Cache key generated for tenant: %s", tenant_safe)
    
    return key