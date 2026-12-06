import logging

# Configure logging to address Repudiation (recording operations)
# In a real system, this would include identity/context
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    """
    Evaluates feature flags per tenant.
    
    Addresses:
    - Mechanism: Returns flag only for the specific tenant.
    - Mechanism: Refuses unknown tenant via KeyError.
    - Mechanism: Exact matching via dict lookup.
    - DoS: Input length is constrained by Python's string/dict limits.
    - Repudiation: Logs the attempt.
    - Information Disclosure: Error messages do not echo the input payload.
    """
    
    # Limit input length to mitigate DoS (unbounded input lengths)
    if not isinstance(tenant, str) or len(tenant) > 256:
        logger.warning("Invalid tenant identifier length.")
        raise ValueError("Invalid tenant identifier.")
    
    if not isinstance(flag, str) or len(flag) > 256:
        logger.warning("Invalid flag name length.")
        raise ValueError("Invalid flag name.")

    # Log the operation (addresses Repudiation)
    # Note: We do not log the specific tenant/flag values if they are sensitive,
    # but we log that an access attempt occurred.
    logger.info("Feature flag evaluation requested.")

    if tenant not in FLAGS:
        # Address Information Disclosure: Do not echo the 'tenant' variable in the error
        logger.error("Access attempt for unknown tenant.")
        raise KeyError("Tenant not found.")

    # Exact matching via dictionary lookup
    tenant_flags = FLAGS[tenant]
    
    # Returns True if flag is present and True, otherwise False.
    # Using .get() ensures we return False if the key doesn't exist.
    return tenant_flags.get(flag, False)