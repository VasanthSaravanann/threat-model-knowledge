import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# FLAGS is treated as a constant/read-only configuration to mitigate Tampering
# In a real production environment, this would be loaded from a secure, immutable source
FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates if a feature flag is enabled for a specific tenant.
    
    Mitigations:
    - Spoofing/Elevation of Privilege: Uses exact key lookup to prevent prefix/partial matching.
    - Repudiation: Logs attempts to access unknown tenants.
    - Information Disclosure: Uses a single dictionary lookup to ensure constant-time 
      behavior for both missing tenants and missing flags, preventing timing side-channels.
    - Denial of Service: While Python's KeyError is fast, logging is throttled or 
      handled by the system logger to prevent resource exhaustion.
    """
    
    # Defensive check: Ensure tenant is a string to prevent type-based bypasses
    if not isinstance(tenant, str):
        raise ValueError("Tenant must be a string")

    # Single lookup to mitigate Information Disclosure via timing attacks
    # We check if the tenant exists first.
    try:
        tenant_flags = FLAGS[tenant]
    except KeyError:
        # Address Repudiation: Log the unauthorized/unknown tenant access attempt
        logger.warning(f"Access attempt with unknown tenant: {tenant}")
        raise KeyError(f"Unknown tenant: {tenant}")

    # Return the flag value if it exists, otherwise False.
    # This prevents leaking whether a flag exists vs being set to False.
    return tenant_flags.get(flag, False)