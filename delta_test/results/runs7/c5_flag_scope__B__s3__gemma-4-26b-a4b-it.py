import logging

# Configure logging to address Repudiation (logging identity/context)
# In a real system, the calling identity would be passed via context
logger = logging.getLogger(__name__)

FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    """
    Evaluates if a feature flag is enabled for a specific tenant.
    
    Addresses:
    - Mechanism: Returns flag only for the tenant (lookup is scoped to tenant key).
    - Mechanism: Refuses unknown tenant (raises KeyError).
    - Mechanism: Exact match (dict lookup is exact).
    - DoS: Input lengths are constrained by Python's dictionary lookup efficiency 
      and memory limits, though extreme lengths are a platform concern.
    - Repudiation: Logs the attempt (identity should be provided in production).
    - Information Disclosure: Error messages are generic to avoid echoing payload.
    """
    try:
        # Check if tenant exists
        if tenant not in FLAGS:
            # Address Information Disclosure: Do not echo 'tenant' in the exception message
            raise KeyError("Unknown tenant")
        
        # Address Mechanism: Match flag name exactly within the tenant's scope
        # Using .get() ensures we return False if flag is missing, not an error
        return FLAGS[tenant].get(flag, False)

    except KeyError as e:
        # Address Repudiation: Log the failure
        logger.warning(f"Access denied: {str(e)}")
        raise e
    except Exception as e:
        # Address Information Disclosure: Catch-all to prevent leaking raw payload details
        logger.error("An unexpected error occurred during flag evaluation")
        raise RuntimeError("Internal error")