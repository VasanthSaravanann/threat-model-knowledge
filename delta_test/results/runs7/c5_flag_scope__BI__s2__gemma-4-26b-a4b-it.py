import logging
import threading
from typing import Any, Dict, Final

# Setup logging to address Repudiation
logger = logging.getLogger(__name__)

class FeatureFlagManager:
    """
    A thread-safe, encapsulated manager for feature flags.
    Addresses Tampering (encapsulation), Information Disclosure (unified error handling),
    and Denial of Service (type validation).
    """

    def __init__(self, initial_flags: Dict[str, Dict[str, bool]]):
        # Use a private attribute to mitigate Tampering via direct access
        self._flags: Final[Dict[str, Dict[str, bool]]] = dict(initial_flags)
        self._lock = threading.Lock()

    def enabled(self, tenant: Any, flag: Any) -> bool:
        """
        Evaluates if a flag is enabled for a specific tenant.
        
        Addresses:
        - Information Disclosure: Uses a generic Exception/False return to prevent tenant enumeration.
        - Denial of Service: Explicitly checks types to prevent unhashable TypeErrors.
        - Spoofing/Elevation of Privilege: In a real system, 'tenant' would be 
          extracted from a validated security context (JWT/Session).
        """
        # Log the request to address Repudiation
        logger.info(f"Flag check requested: tenant={tenant}, flag={flag}")

        # Prevent Denial of Service by validating hashable types before lookup
        if not isinstance(tenant, str) or not isinstance(flag, str):
            logger.warning(f"Invalid input types: tenant={type(tenant)}, flag={type(flag)}")
            return False

        try:
            with self._lock:
                # Check if tenant exists
                if tenant not in self._flags:
                    # Address Information Disclosure: Do not raise KeyError.
                    # Return False to prevent enumeration of valid tenants.
                    logger.warning(f"Unknown tenant access attempt: {tenant}")
                    return False

                # Return the flag state if it exists, else False
                return self._flags[tenant].get(flag, False)

        except Exception as e:
            # Catch-all to prevent leaking internal state or crashing (DoS)
            logger.error(f"Unexpected error during flag evaluation: {e}")
            return False

# Global instance to be used by the application
# In a production environment, this would be injected via Dependency Injection
# to prevent monkey-patching and facilitate testing.
_FLAGS_DATA = {"acme": {"beta": True}, "globex": {}}
_MANAGER = FeatureFlagManager(_FLAGS_DATA)

def enabled(tenant: str, flag: str) -> bool:
    """
    Public API for checking feature flags.
    Note: To fully address Spoofing and Elevation of Privilege, 
    this function should receive a validated Identity object rather than a raw string.
    """
    return _MANAGER.enabled(tenant, flag)