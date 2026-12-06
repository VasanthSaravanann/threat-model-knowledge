import logging

# Configure audit logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("database_restore")

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    """
    Restores database tables from a descriptor.
    Addresses threat model:
    - Spoofing: Validates actor identity/role.
    - Tampering: Strict whitelist validation of tables.
    - Repudiation: Logs every restore attempt.
    - DoS: Limits the number of tables per request.
    - EoP: Checks for specific 'admin' permission.
    """
    
    # Address Spoofing and Elevation of Privilege
    # Ensure actor is authenticated and possesses the required role
    if not actor or not getattr(actor, 'is_authenticated', False):
        logger.warning(f"Unauthorized restore attempt by unauthenticated actor: {actor}")
        raise PermissionError("Actor must be authenticated to perform restore.")
    
    if not getattr(actor, 'is_admin', False):
        logger.warning(f"Unauthorized restore attempt by non-admin actor: {getattr(actor, 'id', 'unknown')}")
        raise PermissionError("Actor does not have administrative privileges.")

    # Validate descriptor structure to prevent crashes/DoS
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format: expected dictionary.")

    # Address Tampering: Ensure descriptor is signed (simulated check)
    if not descriptor.get("signed", False):
        logger.error(f"Tampering detected: unsigned descriptor provided by {getattr(actor, 'id', 'unknown')}")
        raise ValueError("Descriptor signature is missing or invalid.")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Descriptor 'tables' must be a list.")

    # Address Denial of Service: Limit the number of tables to prevent resource exhaustion
    if len(tables_to_restore) > 100:
        logger.error(f"DoS attempt: too many tables requested by {getattr(actor, 'id', 'unknown')}")
        raise ValueError("Too many tables requested in a single restore operation.")

    # Address Tampering: Validate against ALLOWED_TABLES whitelist
    restored_list = []
    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            logger.error(f"Tampering detected: disallowed table '{table}' requested by {getattr(actor, 'id', 'unknown')}")
            raise ValueError(f"Table '{table}' is not permitted for restoration.")
        restored_list.append(table)

    # Address Repudiation: Audit log of successful restore
    logger.info(f"Actor {getattr(actor, 'id', 'unknown')} successfully restored tables: {restored_list}")
    
    return restored_list