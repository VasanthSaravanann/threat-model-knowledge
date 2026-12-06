import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)

ALLOWED_TABLES = {"users", "orders"}
MAX_INPUT_LENGTH = 4096

def restore(descriptor, actor):
    # Address Denial of Service: check input length
    if not isinstance(descriptor, dict) or len(str(descriptor)) > MAX_INPUT_LENGTH:
        raise ValueError("Invalid input size")

    # Address PermissionError: check privileged actor
    # Assuming actor object has an 'is_privileged' attribute or similar
    if not getattr(actor, 'is_privileged', False):
        logger.warning(f"Unauthorized restore attempt by actor: {actor}")
        raise PermissionError("Actor is not privileged")

    # Address Mechanism: refuse unsigned archive
    if not descriptor.get("signed"):
        logger.warning(f"Unsigned archive restore attempt by actor: {actor}")
        raise ValueError("Archive is not signed")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Invalid tables format")

    # Address Denial of Service: check list length
    if len(tables_to_restore) > 100:
        raise ValueError("Too many tables requested")

    restored = []
    for table in tables_to_restore:
        # Address Mechanism: refuse table outside allow-list
        if table not in ALLOWED_TABLES:
            # Address Information Disclosure: generic error message, do not echo payload
            logger.error(f"Actor {actor} attempted to restore forbidden table")
            raise ValueError("Invalid table specified")
        restored.append(table)

    # Address Repudiation: record successful operation
    logger.info(f"Actor {actor} successfully restored tables: {restored}")
    return restored