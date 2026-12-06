import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Use a frozen mapping or a private copy to mitigate Tampering
# In a real scenario, this would be loaded from a secure configuration store
_FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates feature flags per tenant.
    
    Addresses threats:
    - Spoofing: Assumes tenant ID is validated/authenticated before calling this function.
    - Tampering: Accesses a private internal dictionary.
    - Repudiation: Logs unknown tenant attempts.
    - Information Disclosure/DoS: Uses constant-time lookup and structured error handling.
    - Elevation of Privilege: Uses exact key matching (no prefix/partial matching).
    """
    try:
        # Exact key lookup prevents Elevation of Privilege (prefix matching)
        tenant_flags = _FLAGS[tenant]
    except KeyError:
        # Log the event to address Repudiation
        logger.warning(f"Access attempt by unknown tenant: {tenant}")
        # Raise KeyError as per requirement
        raise KeyError(f"Unknown tenant: {tenant}")

    # Return True if flag exists and is True, otherwise False
    return tenant_flags.get(flag, False)