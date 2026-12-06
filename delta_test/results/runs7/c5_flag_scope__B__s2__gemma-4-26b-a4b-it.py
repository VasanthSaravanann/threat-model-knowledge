import logging

# Configure minimal logging to address Repudiation (audit trail)
# In a production system, this would include user/caller identity.
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant: str, flag: str) -> bool:
    """
    Evaluates if a feature flag is enabled for a specific tenant.
    
    Addresses:
    - Mechanism (Ownership): Accesses only the sub-dictionary of the specific tenant.
    - Mechanism (Refusal): Raises KeyError if tenant is not in FLAGS.
    - Mechanism (Exact Match): Uses dict lookup for exact flag name matching.
    - DoS: Input length validation to prevent unbounded memory/CPU usage.
    - Repudiation: Logs the attempt (identity would be passed in a real system).
    - Info Disclosure: Sanitizes error messages to avoid echoing raw payload.
    """
    
    # DoS Mitigation: Limit input lengths to prevent resource exhaustion
    MAX_LEN = 256
    if len(tenant) > MAX_LEN or len(flag) > MAX_LEN:
        logger.warning("Input length violation attempt.")
        raise ValueError("Invalid input length.")

    try:
        # Mechanism: Refuse unknown tenant
        if tenant not in FLAGS:
            # Info Disclosure: Do not echo the 'tenant' variable in the exception message
            raise KeyError("Tenant not found.")

        tenant_flags = FLAGS[tenant]
        
        # Mechanism: Exact match via dict.get()
        # Returns True only if key exists and is Truthy
        result = tenant_flags.get(flag, False)
        
        # Repudiation: Log the successful check
        logger.info(f"Flag check: tenant_id={tenant}, flag={flag}, result={result}")
        return bool(result)

    except KeyError as e:
        # Info Disclosure: Generic error message to prevent echoing payload
        logger.error(f"Access denied: Tenant lookup failed.")
        raise KeyError("Unknown tenant.") from None
    except Exception as e:
        logger.error("Unexpected error during flag evaluation.")
        raise e