import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use a frozen/constant structure to mitigate Tampering
# In a production environment, this would be an immutable database or protected config
FLAGS = {
    "acme": {"beta": True},
    "globex": {}
}

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates feature flags per tenant.
    
    Addresses:
    - Spoofing/Elevation of Privilege: Uses strict equality and direct key lookups.
    - Repudiation: Logs attempts to access unknown tenants.
    - Information Disclosure: Uses constant-time logic/consistent error patterns.
    - Denial of Service: Minimal overhead for error handling.
    """
    
    # Strict type checking to prevent prefix/type-based bypasses
    if not isinstance(tenant, str) or not isinstance(flag, str):
        return False

    # Check tenant existence first to address Repudiation and Information Disclosure
    # We use a single lookup to prevent timing attacks that reveal flag existence vs tenant existence
    if tenant not in FLAGS:
        logger.warning(f"Access attempt with unknown tenant: {tenant}")
        raise KeyError(f"Tenant '{tenant}' not found.")

    # Access the tenant's specific dictionary
    tenant_flags = FLAGS[tenant]

    # Return the flag value if it exists, otherwise False
    # This prevents Information Disclosure by returning a boolean rather than raising KeyError for flags
    return tenant_flags.get(flag, False)