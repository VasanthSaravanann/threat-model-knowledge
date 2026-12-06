import logging

# Configure logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ALLOWED_TABLES = {"users", "orders"}
PRIVILEGED_ACTORS = {"admin", "superuser"}

def restore(descriptor, actor):
    """
    Restores tables based on a descriptor.
    
    Addresses:
    - Mechanism (Unsigned): Checks descriptor.get("signed")
    - Mechanism (Allow-list): Validates all tables against ALLOWED_TABLES
    - Mechanism (Privileged): Checks actor against PRIVILEGED_ACTORS
    - Denial of Service: Implements length constraints on input types
    - Repudiation: Logs the actor and the intent (not the payload)
    - Information Disclosure: Generic error messages to avoid echoing payload
    """
    
    # Address DoS: Limit input size/type to prevent memory exhaustion/unbounded processing
    if not isinstance(descriptor, dict) or len(descriptor) > 10:
        raise ValueError("Invalid descriptor format")
    
    if not isinstance(actor, str) or len(actor) > 64:
        raise ValueError("Invalid actor identity")

    # Address Repudiation: Log the attempt with identity
    logger.info(f"Restore attempt initiated by actor: {actor}")

    # Address Mechanism: Permission check
    if actor not in PRIVILEGED_ACTORS:
        logger.warning(f"Unauthorized restore attempt by actor: {actor}")
        raise PermissionError("Access denied")

    # Address Mechanism: Signature check
    if not descriptor.get("signed") is True:
        logger.warning(f"Unsigned archive rejected by actor: {actor}")
        raise ValueError("Archive must be signed")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list) or len(tables_to_restore) > 100:
        raise ValueError("Invalid tables list")

    restored = []
    for table in tables_to_restore:
        # Address Mechanism: Allow-list check
        if table not in ALLOWED_TABLES:
            # Address Information Disclosure: Do not echo the invalid table name in the exception
            logger.warning(f"Invalid table requested by {actor}")
            raise ValueError("Invalid table specified")
        restored.append(table)

    logger.info(f"Successfully restored tables: {restored} by actor: {actor}")
    return restored