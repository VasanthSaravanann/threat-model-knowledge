import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Use a frozen/private structure to mitigate Tampering (in a real app, this would be an immutable DB/Config)
_FLAGS = {
    "acme": {"beta": True},
    "globex": {}
}

# Constant to mitigate Denial of Service (Max length of tenant name)
MAX_TENANT_NAME_LEN = 256

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates feature flags per tenant.
    
    Addresses:
    - Spoofing/Information Disclosure: Strict tenant lookup.
    - Tampering: Uses internal _FLAGS.
    - Repudiation: Logs access attempts.
    - DoS: Validates tenant name length.
    - Elevation of Privilege: Raises KeyError for unknown tenants instead of defaulting.
    """
    
    # Mitigation: Denial of Service (Length check)
    if not isinstance(tenant, str) or len(tenant) > MAX_TENANT_NAME_LEN:
        logger.warning(f"Invalid tenant name attempt: {tenant}")
        raise ValueError("Invalid tenant name length")

    # Mitigation: Elevation of Privilege (Strict existence check)
    if tenant not in _FLAGS:
        logger.error(f"Access attempt for unknown tenant: {tenant}")
        raise KeyError(f"Tenant '{tenant}' is unknown")

    # Mitigation: Information Disclosure (Controlled access)
    # We only return the boolean state of the specific flag requested.
    tenant_flags = _FLAGS[tenant]
    result = tenant_flags.get(flag, False)

    # Mitigation: Repudiation (Audit log)
    logger.info(f"Tenant: {tenant} | Flag: {flag} | Enabled: {result}")
    
    return result