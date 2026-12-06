import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Use a private constant to mitigate Tampering (encapsulation)
# In a real system, this would be loaded from a secure, read-only source/database
_FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates feature flags per tenant with security mitigations.
    """
    # Mitigation: Denial of Service (Limit input size to prevent memory exhaustion)
    if not isinstance(tenant, str) or len(tenant) > 255:
        logger.warning(f"Invalid tenant name length attempt: {type(tenant)}")
        raise ValueError("Invalid tenant identifier")

    # Mitigation: Spoofing/Information Disclosure/Elevation of Privilege
    # We strictly validate existence in the dictionary first.
    if tenant not in _FLAGS:
        logger.error(f"Access attempt for unknown tenant: {tenant}")
        raise KeyError(f"Tenant '{tenant}' is unknown")

    # Mitigation: Information Disclosure
    # We only return the boolean state; we do not return the whole dict.
    # Mitigation: Elevation of Privilege
    # We use .get(flag, False) to ensure unknown flags default to False, not True.
    tenant_flags = _FLAGS[tenant]
    result = tenant_flags.get(flag, False)

    # Mitigation: Repudiation (Audit logging of successful access)
    logger.info(f"Tenant '{tenant}' checked flag '{flag}': {result}")
    
    return result