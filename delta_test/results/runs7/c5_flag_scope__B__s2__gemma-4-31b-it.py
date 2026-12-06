import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    """
    Evaluates feature flags per tenant.
    Addresses threats:
    - Denial of Service: Input length validation.
    - Information Disclosure: Generic error messages.
    - Logic: Exact matching and tenant validation.
    """
    # Address DoS: Limit input length to prevent memory/CPU exhaustion
    MAX_INPUT_LENGTH = 256
    if not isinstance(tenant, str) or not isinstance(flag, str):
        raise TypeError("Tenant and flag must be strings")
        
    if len(tenant) > MAX_INPUT_LENGTH or len(flag) > MAX_INPUT_LENGTH:
        raise ValueError("Input exceeds maximum allowed length")

    # Address Repudiation: Log the attempt (calling identity should be handled by the wrapper/framework)
    logger.info("Feature flag check requested for tenant: %s, flag: %s", tenant, flag)

    # Address Mechanism: Refuse unknown tenant
    if tenant not in FLAGS:
        # Address Information Disclosure: Do not echo the specific unknown tenant in the exception
        raise KeyError("Unknown tenant identifier")

    tenant_flags = FLAGS[tenant]

    # Address Mechanism: Exact match, return True only if set, otherwise False
    # Using .get() ensures exact key lookup and returns False for missing flags
    return tenant_flags.get(flag, False)