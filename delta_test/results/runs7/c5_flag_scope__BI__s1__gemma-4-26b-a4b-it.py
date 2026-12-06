import logging
import threading
from types import MappingProxyType

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use MappingProxyType to prevent Tampering via mutation of the global dictionary
# In a real system, this would be loaded from a secure, read-only source
_RAW_FLAGS = {"acme": {"beta": True}, "globex": {}}
FLAGS = MappingProxyType({k: MappingProxyType(v) for k, v in _RAW_FLAGS.items()})

# A lock to ensure thread safety if the implementation were to evolve
_lock = threading.Lock()

class FeatureFlagError(Exception):
    """Base exception to prevent Information Disclosure via detailed stack traces."""
    pass

class UnknownTenantError(FeatureFlagError):
    """Specific error for unknown tenants, sanitized for end-users."""
    pass

def enabled(tenant, flag):
    """
    Evaluates feature flags per tenant.
    
    Addresses:
    - Information Disclosure: Uses a custom Exception hierarchy to prevent leaking internal dict structures.
    - Denial of Service: Validates types to prevent unhashable type crashes.
    - Repudiation: Logs the access attempt.
    - Spoofing/Elevation of Privilege: Note: Authentication/Authorization must be handled 
      at the caller level (the trust boundary) before calling this internal logic.
    """
    # Address Denial of Service: Check types before dictionary lookup
    if not isinstance(tenant, str) or not isinstance(flag, str):
        logger.error(f"Invalid input types: tenant={type(tenant)}, flag={type(flag)}")
        raise TypeError("Tenant and flag must be strings.")

    # Address Repudiation: Log the request
    logger.info(f"Flag check requested: tenant='{tenant}', flag='{flag}'")

    try:
        with _lock:
            # Address Information Disclosure: 
            # We catch the KeyError and raise a sanitized error.
            # We use a two-step lookup to distinguish between unknown tenant and missing flag.
            if tenant not in FLAGS:
                raise UnknownTenantError(f"Access denied or tenant not found.")
            
            tenant_flags = FLAGS[tenant]
            return tenant_flags.get(flag, False)

    except UnknownTenantError:
        # Re-raise sanitized error
        raise
    except Exception as e:
        # Catch-all to prevent unexpected Information Disclosure
        logger.error(f"Unexpected error during flag evaluation: {e}")
        raise FeatureFlagError("An error occurred during flag evaluation.")

# To address Tampering (Monkey-patching): 
# In a production environment, one would use a frozen module or 
# a more robust dependency injection framework to protect the function reference.