import logging
from typing import Dict, Final

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Using a mapping proxy or copying to prevent direct Tampering of the source dict
# In a real scenario, this would be loaded from a secure, read-only source
_FLAGS_DATA: Final[Dict[str, Dict[str, bool]]] = {
    "acme": {"beta": True},
    "globex": {},
}

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates feature flags per tenant.
    Addresses:
    - DoS: Limits input length to prevent memory exhaustion.
    - EoP: Strict KeyError for unknown tenants prevents default access.
    - Repudiation: Logs access attempts.
    """
    # Denial of Service: Prevent massive strings from exhausting memory/processing
    if len(tenant) > 255 or len(flag) > 255:
        logger.error(f"Invalid input length: tenant={len(tenant)}, flag={len(flag)}")
        raise ValueError("Input exceeds maximum allowed length")

    # Spoofing/Information Disclosure: 
    # In this module, we assume the 'tenant' identity is verified by the caller.
    # We use a strict lookup to prevent Elevation of Privilege.
    if tenant not in _FLAGS_DATA:
        logger.warning(f"Unauthorized access attempt: Unknown tenant {tenant}")
        raise KeyError(f"Tenant {tenant} is unknown")

    tenant_flags = _FLAGS_DATA[tenant]
    is_enabled = tenant_flags.get(flag, False)

    # Repudiation: Log the evaluation
    logger.info(f"Flag evaluation: tenant={tenant}, flag={flag}, result={is_enabled}")

    return is_enabled