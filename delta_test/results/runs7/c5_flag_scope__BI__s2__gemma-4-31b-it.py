import logging
from types import MappingProxyType
from typing import Any

# Use MappingProxyType to prevent mutation of the global FLAGS dictionary (Tampering)
_FLAGS_DATA = {
    "acme": {"beta": True},
    "globex": {},
}
FLAGS = MappingProxyType(_FLAGS_DATA)

# Configure logging to ensure traceability (Repudiation)
logger = logging.getLogger(__name__)

def enabled(tenant: Any, flag: Any) -> bool:
    """
    Evaluate feature flags per tenant.
    
    Args:
        tenant: The tenant identifier.
        flag: The flag name.
    Returns:
        True if the tenant has the flag set to True, otherwise False.
    Raises:
        KeyError: If the tenant is unknown.
    """
    # Log the request to prevent Repudiation
    logger.info(f"Checking flag '{flag}' for tenant '{tenant}'")

    try:
        # Validate that tenant and flag are hashable to prevent DoS via TypeError
        # Dictionary lookup handles the hashability check internally; we catch TypeError
        tenant_flags = FLAGS[tenant]
        
        # Return True if flag is present and truthy, otherwise False
        # Using .get() avoids KeyError for missing flags within a known tenant
        return bool(tenant_flags.get(flag, False))

    except TypeError as e:
        # Prevent Denial of Service by catching unhashable types
        logger.error(f"Invalid type provided for lookup: {e}")
        raise TypeError("Tenant and flag must be hashable types") from e
    except KeyError:
        # The requirement specifies raising KeyError for unknown tenants.
        # To mitigate Information Disclosure via side-channels or exception leaks,
        # the calling layer should handle this exception and return a generic error.
        logger.warning(f"Unknown tenant requested: {tenant}")
        raise KeyError(f"Tenant '{tenant}' not found")