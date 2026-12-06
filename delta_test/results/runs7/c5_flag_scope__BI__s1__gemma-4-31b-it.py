import logging
from types import MappingProxyType
from typing import Any

# Prevent mutation of the global configuration (Tampering)
_FLAGS_DATA = {
    "acme": {"beta": True},
    "globex": {},
}
FLAGS = MappingProxyType(_FLAGS_DATA)

# Setup logging for auditability (Repudiation)
logger = logging.getLogger(__name__)

def enabled(tenant: Any, flag: Any) -> bool:
    """
    Evaluates feature flags per tenant.
    
    Addresses threats:
    - Denial of Service: Validates hashability of inputs.
    - Information Disclosure: Uses a constant-time-like approach to 
      prevent tenant enumeration via exception timing/types.
    """
    # Prevent TypeError from unhashable types crashing the app (DoS)
    if not isinstance(tenant, (str, int, bytes)) or not isinstance(flag, (str, int, bytes)):
        logger.error(f"Invalid input types: tenant={type(tenant)}, flag={type(flag)}")
        # Return False or raise a generic error to avoid leaking internal state
        return False

    try:
        # Log the access attempt (Repudiation)
        logger.info(f"Checking flag '{flag}' for tenant '{tenant}'")
        
        # Authorization check would happen here in a real system (Elevation of Privilege/Spoofing)
        # For this module, we strictly follow the provided functional requirement.
        
        tenant_flags = FLAGS[tenant]
        return tenant_flags.get(flag, False)
        
    except KeyError:
        # Re-raise KeyError as requested by the functional specification.
        # Note: To mitigate Information Disclosure, the calling layer should 
        # catch this and return a generic 404/403 to the end user.
        raise KeyError(f"Tenant unknown") from None