import logging

ALLOWED_TABLES = {"users", "orders"}
MAX_TABLES = 100

# Configure audit logging to address Repudiation
logger = logging.getLogger("database_restore")
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)

def restore(descriptor, actor):
    """
    Restores database tables based on a descriptor.
    
    Addresses threats:
    - Spoofing: Expects actor to be a validated object/identity (handled by caller/system).
    - Tampering (Signature): Validates 'signed' key (Note: In a real system, this would involve cryptographic verification).
    - Tampering (Tables): Validates all requested tables against ALLOWED_TABLES.
    - Repudiation: Logs every attempt including actor and descriptor details.
    - Information Disclosure: Strict whitelist validation prevents path traversal.
    - Denial of Service: Limits the number of tables allowed in a single descriptor.
    - Elevation of Privilege: Uses strict whitelist and avoids dynamic execution.
    """
    
    # Audit Log (Repudiation)
    logger.info(f"Restore attempt by actor: {actor} with descriptor: {descriptor}")

    # Type and Structure Validation
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")
    
    if not isinstance(actor, str) or not actor:
        # In a real implementation, actor would be a validated Identity object.
        # For this module, we ensure it is a non-empty string to prevent identity spoofing via null/empty values.
        raise PermissionError("Unauthorized actor")

    # Signature Check (Tampering)
    # Note: This implementation checks for the presence of the flag. 
    # A production version must verify a cryptographic signature against a public key.
    if not descriptor.get("signed") is True:
        raise ValueError("Descriptor must be signed")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Descriptor 'tables' must be a list")

    # Denial of Service protection
    if len(tables_to_restore) > MAX_TABLES:
        raise ValueError("Too many tables requested in descriptor")

    restored_list = []

    for table in tables_to_restore:
        # Tampering & Information Disclosure protection
        # Strict whitelist validation ensures no path traversal or unauthorized tables
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Unauthorized or invalid table: {table}")
        
        # Simulate restoration logic
        restored_list.append(table)

    logger.info(f"Successfully restored tables: {restored_list} by actor: {actor}")
    return restored_list