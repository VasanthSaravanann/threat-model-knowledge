import logging
from types import MappingProxyType

# Use MappingProxyType to prevent mutation of the global FLAGS dictionary (Tampering)
_FLAGS = {
    "acme": {"beta": True},
    "globex": {}
}
FLAGS = MappingProxyType(_FLAGS)

# Configure logging to track requests (Repudiation)
logger = logging.getLogger(__name__)

def enabled(tenant, flag):
    """
    Evaluates feature flags per tenant.
    """
    # Validate input types to prevent TypeError crashes (Denial of Service)
    if not isinstance(tenant, (str, int)) or not isinstance(flag, (str, int)):
        logger.error("Invalid input types provided to enabled()")
        raise TypeError("Tenant and flag must be hashable types (str or int).")

    try:
        # Dictionary lookup
        tenant_flags = FLAGS[tenant]
        
        # Log the access attempt (Repudiation/Audit)
        logger.info(f"Flag check: tenant={tenant}, flag={flag}")
        
        # Return True if flag is set, otherwise False
        return tenant_flags.get(flag, False)

    except KeyError:
        # Log the missing tenant attempt (Information Disclosure/Security Monitoring)
        logger.warning(f"Access attempt for unknown tenant: {tenant}")
        # Raise KeyError as per requirement. 
        # Note: To mitigate Information Disclosure, the calling layer 
        # should catch this and return a generic error to the end user.
        raise KeyError(f"Tenant {tenant} is unknown.")