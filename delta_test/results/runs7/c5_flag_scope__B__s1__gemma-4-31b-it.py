import logging

# Configure minimal logging to address repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

FLAGS = {
    "acme": {"beta": True}, 
    "globex": {}
}

# Define constraints to mitigate DoS (unbounded input lengths)
MAX_INPUT_LENGTH = 256

def enabled(tenant, flag):
    """
    Evaluates feature flags per tenant.
    """
    # Address DoS: Validate input lengths
    if not isinstance(tenant, str) or not isinstance(flag, str):
        raise TypeError("Inputs must be strings")
    
    if len(tenant) > MAX_INPUT_LENGTH or len(flag) > MAX_INPUT_LENGTH:
        raise ValueError("Input exceeds maximum allowed length")

    # Address Repudiation: Record the operation
    # In a real scenario, the calling identity would be passed as an argument
    logger.info(f"Flag check requested for tenant: {tenant}, flag: {flag}")

    # Address Mechanism: Refuse unknown tenant
    if tenant not in FLAGS:
        # Address Information Disclosure: 
        # Raise KeyError without echoing the specific payload in the message
        raise KeyError("Tenant not found")

    tenant_flags = FLAGS[tenant]

    # Address Mechanism: Match flag names exactly (dict lookup ensures this)
    # Return True if the tenant has the flag set, otherwise False
    return tenant_flags.get(flag, False)