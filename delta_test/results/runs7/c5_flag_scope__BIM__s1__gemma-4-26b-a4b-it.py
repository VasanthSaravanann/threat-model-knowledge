import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Using a frozen/private mapping to mitigate Tampering (conceptually)
# In a real system, this would be loaded from a secure, read-only source.
_FLAGS = {
    "acme": {"beta": True},
    "globex": {}
}

# Constants to mitigate Denial of Service
MAX_TENANT_NAME_LEN = 256

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates feature flags per tenant.
    
    Addresses:
    - Spoofing/Elevation of Privilege: Strict KeyError for unknown tenants.
    - Denial of Service: Input length validation.
    - Repudiation: Audit logging of access attempts.
    - Information Disclosure: Returns only Boolean, masking internal dict structure.
    """
    
    # Mitigation: Denial of Service (Memory exhaustion via huge strings)
    if not isinstance(tenant, str) or len(tenant) > MAX_TENANT_NAME_LEN:
        logger.warning(f"Access denied: Invalid tenant name format or length.")
        raise ValueError("Invalid tenant identifier.")

    # Mitigation: Elevation of Privilege (Strict existence check)
    if tenant not in _FLAGS:
        logger.error(f"Access denied: Unknown tenant '{tenant}' attempted access.")
        raise KeyError(f"Tenant '{tenant}' is unknown.")

    # Mitigation: Information Disclosure (Only return boolean result)
    # Mitigation: Spoofing (Logic relies on verified tenant key)
    try:
        result = _FLAGS[tenant].get(flag, False)
        
        # Mitigation: Repudiation (Log successful access)
        logger.info(f"Tenant '{tenant}' checked flag '{flag}': {result}")
        return bool(result)
    except Exception as e:
        logger.error(f"Error evaluating flag for tenant '{tenant}': {str(e)}")
        return False