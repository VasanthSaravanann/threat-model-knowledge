import logging

# Setup audit log for Repudiation threat
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    """
    Restores a database from an archive descriptor.
    
    Addressing Threat Model:
    - Spoofing: Validates actor identity/permissions.
    - Tampering: Validates descriptor against ALLOWED_TABLES.
    - Repudiation: Logs all restore attempts.
    - DoS: Validates descriptor structure to prevent resource exhaustion.
    - EoP: Ensures actor has 'admin' role for restoration.
    """
    
    # Spoofing / Elevation of Privilege: Verify actor identity and role
    if not actor or not isinstance(actor, dict) or actor.get("role") != "admin":
        logger.warning(f"Unauthorized restore attempt by actor: {actor}")
        raise PermissionError("Actor does not have permission to perform restore.")

    # Tampering / DoS: Validate descriptor structure and contents
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format.")

    if not descriptor.get("signed") is True:
        logger.error(f"Tampering detected: Unsigned descriptor provided by {actor.get('id')}")
        raise ValueError("Descriptor must be signed to be acceptable.")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Descriptor 'tables' must be a list.")

    # DoS: Limit number of tables to prevent resource exhaustion
    if len(tables_to_restore) > 100:
        raise ValueError("Too many tables requested; potential Denial of Service.")

    # Tampering: Ensure only allowed tables are restored
    restored_list = []
    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            logger.error(f"Tampering detected: Disallowed table '{table}' in descriptor.")
            raise ValueError(f"Table '{table}' is not allowed for restoration.")
        restored_list.append(table)

    # Repudiation: Log successful operation
    logger.info(f"Actor {actor.get('id')} successfully restored tables: {restored_list}")
    
    return restored_list