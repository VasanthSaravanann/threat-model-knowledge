import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    """
    Evaluates feature flags per tenant.
    Addresses threats:
    - Input lengths: Validated to prevent DoS.
    - Information disclosure: Generic error messages.
    - Repudiation: Logged operation.
    - Logic: Exact match, tenant ownership, and unknown tenant handling.
    """
    # Limit input length to prevent unbounded memory/processing (DoS)
    if len(str(tenant)) > 256 or len(str(flag)) > 256:
        raise ValueError("Input exceeds maximum allowed length")

    # Log the request to prevent Repudiation
    logger.info("Feature flag check requested for tenant: %s, flag: %s", tenant, flag)

    try:
        # Ensure the tenant exists in the database
        tenant_flags = FLAGS[tenant]
        
        # Return True if flag is set, otherwise False (Exact match)
        return tenant_flags.get(flag, False)
        
    except KeyError:
        # Raise KeyError for unknown tenants. 
        # We do not echo the tenant name in the exception to prevent Information Disclosure.
        raise KeyError("The requested tenant identifier is unknown") from None