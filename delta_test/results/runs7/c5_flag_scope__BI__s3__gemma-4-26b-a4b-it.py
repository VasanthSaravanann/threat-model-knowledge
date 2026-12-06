import logging
import threading
from typing import Any, Dict, Final

# Configure logging to prevent Repudiation
logger = logging.getLogger(__name__)

class FeatureFlagManager:
    """
    A thread-safe, encapsulated manager for feature flags to mitigate 
    Tampering, Information Disclosure, and Denial of Service.
    """
    
    def __init__(self, initial_flags: Dict[str, Dict[str, bool]]):
        # Use a private attribute to mitigate direct Tampering via global access
        self.__flags: Final[Dict[str, Dict[str, bool]]] = {
            str(k): dict(v) for k, v in initial_flags.items()
        }
        self._lock = threading.Lock()

    def enabled(self, tenant: Any, flag: Any) -> bool:
        """
        Evaluates feature flags per tenant.
        
        Mitigations:
        - Information Disclosure: Returns False for unknown tenants instead of KeyError.
        - Denial of Service: Catches TypeError for unhashable inputs.
        - Repudiation: Logs the access attempt.
        """
        try:
            # Ensure inputs are strings to prevent type confusion/DoS
            if not isinstance(tenant, str) or not isinstance(flag, str):
                raise TypeError("Tenant and flag must be strings")

            with self._lock:
                # Mitigation for Information Disclosure: 
                # We do not raise KeyError for unknown tenants.
                # We return False to prevent tenant enumeration.
                tenant_flags = self.__flags.get(tenant)
                if tenant_flags is None:
                    return False
                
                result = tenant_flags.get(flag, False)
                
                logger.info("Flag check: tenant=%s, flag=%s, result=%s", tenant, flag, result)
                return result

        except TypeError as e:
            logger.error("Invalid input type: %s", str(e))
            return False
        except Exception as e:
            logger.error("Unexpected error during flag evaluation: %s", str(e))
            return False

# Global instance to prevent monkey-patching of a raw function
# and to encapsulate the FLAGS dictionary.
FLAGS = {"acme": {"beta": True}, "globex": {}}
_manager = FeatureFlagManager(FLAGS)

def enabled(tenant: str, flag: str) -> bool:
    """
    Public API.
    Note: Authentication and Authorization (Spoofing/Elevation of Privilege) 
    must be handled by the caller/middleware before invoking this function.
    """
    return _manager.enabled(tenant, flag)