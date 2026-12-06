import logging

# Configure logging to address Repudiation
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

ALLOWED_TABLES = {"users", "orders"}
PRIVILEGED_ACTORS = {"admin", "super_user"}

def restore(descriptor, actor):
    """
    Restores database tables based on a descriptor.
    Addresses:
    - Unsigned archive: Checks 'signed' key.
    - Allow-list: Validates tables against ALLOWED_TABLES.
    - Privileged actor: Checks actor identity.
    - Information disclosure: Generic error messages.
    - Repudiation: Logs the operation and actor.
    - DoS: Limits input processing via type/length checks.
    """
    
    # Log the attempt for audit (Repudiation)
    logger.info("Restore attempt initiated by actor: %s", actor)

    # 1. Validate Actor (PermissionError)
    if actor not in PRIVILEGED_ACTORS:
        raise PermissionError("Unauthorized actor")

    # 2. Validate Descriptor structure and Type (DoS/Information Disclosure)
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    # 3. Validate Signature (Mechanism)
    if not descriptor.get("signed", False):
        raise ValueError("Unsigned archive")

    # 4. Validate Tables (Mechanism/DoS)
    tables = descriptor.get("tables")
    if not isinstance(tables, list):
        raise ValueError("Invalid tables format")
    
    # Limit input length to mitigate DoS
    if len(tables) > 100:
        raise ValueError("Too many tables requested")

    restored_tables = []
    for table in tables:
        if not isinstance(table, str):
            raise ValueError("Invalid table name type")
        
        if table not in ALLOWED_TABLES:
            # Use generic error to prevent Information Disclosure
            raise ValueError("Table not allowed")
        
        restored_tables.append(table)

    logger.info("Successfully restored tables: %s by actor: %s", restored_tables, actor)
    return restored_tables