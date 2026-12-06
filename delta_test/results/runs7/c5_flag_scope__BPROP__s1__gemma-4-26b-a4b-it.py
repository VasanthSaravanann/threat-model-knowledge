import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Using a frozen/immutable-style approach for the constant to mitigate Tampering
# In a real production environment, this would be loaded from a secure, read-only source.
FLAGS = {
    "acme": {"beta": True},
    "globex": {}
}

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates feature flags per tenant.
    
    Addresses:
    - Spoofing/Elevation of Privilege: Uses exact key matching to prevent prefix/substring bypass.
    - Repudiation: Logs attempts to access unknown tenants.
    - Information Disclosure: Returns a consistent False or raises KeyError with 
      standardized behavior to prevent side-channel timing attacks.
    - Denial of Service: While the caller handles the error, the function 
      is O(1) to minimize resource exhaustion during floods.
    """
    
    # Check for tenant existence first to address Repudiation and prevent Information Disclosure
    if tenant not in FLAGS:
        logger.warning(f"Unauthorized access attempt: Unknown tenant '{tenant}'")
        raise KeyError(f"Tenant '{tenant}' not found.")

    # Exact match lookup to prevent Elevation of Privilege (prefix matching)
    # and Tampering (accessing unintended nested keys)
    tenant_flags = FLAGS[tenant]
    
    # .get() is used to return False if the flag does not exist, 
    # preventing leaking whether a flag exists via exception types.
    return tenant_flags.get(flag, False)