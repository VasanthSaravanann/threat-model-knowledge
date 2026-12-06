import logging

# Configure basic logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Using a private variable to reduce accidental Tampering/Information Disclosure
# In a production environment, this would be loaded from a secure, read-only source
_FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    """
    Evaluate feature flags per tenant.
    
    Addresses Threat Model:
    - Spoofing: Assumes caller provides authenticated tenant identity.
    - Tampering: _FLAGS is treated as internal; not exposed via API.
    - Repudiation: Logs access attempts.
    - Information Disclosure: Returns boolean, doesn't leak entire dict.
    - DoS: Basic input validation on tenant name length.
    - EoP: Raises KeyError for unknown tenants to prevent default-on behavior.
    """
    # Address DoS: Prevent memory exhaustion from massive strings
    if not isinstance(tenant, str) or len(tenant) > 255:
        logger.warning(f"Invalid tenant identifier provided: {type(tenant)}")
        raise ValueError("Invalid tenant identifier")

    # Address EoP: Strict check for tenant existence
    if tenant not in _FLAGS:
        logger.error(f"Unauthorized access attempt: Unknown tenant {tenant}")
        raise KeyError(f"Tenant {tenant} is unknown")

    # Resolve flag state
    tenant_flags = _FLAGS[tenant]
    is_enabled = tenant_flags.get(flag, False)

    # Address Repudiation: Log the evaluation
    logger.info(f"Tenant: {tenant} | Flag: {flag} | Result: {is_enabled}")

    return is_enabled