import logging

ALLOWED_TABLES = {"users", "orders"}
MAX_TABLES_COUNT = 100

# Configure basic audit logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def restore(descriptor, actor):
    """
    Restores a database from an archive descriptor.
    
    :param descriptor: dict containing 'tables' (list) and 'signed' (bool)
    :param actor: object or string representing the identity of the requester
    :raises ValueError: if descriptor is invalid or contains unauthorized tables
    :raises PermissionError: if the actor is not authorized
    :return: list of restored tables
    """
    # Spoofing: Validate that actor is a trusted identity (e.g., a specific authorized type or value)
    # In a real scenario, this would check against a session or a secure identity provider.
    if not isinstance(actor, (str, dict)) or not actor:
        raise PermissionError("Invalid or missing actor identity.")
    
    # Simple authorization check for the actor
    # Assuming 'admin' is the only authorized identity for this example
    if actor != "admin":
        raise PermissionError(f"Actor {actor} does not have permission to restore.")

    # Validation of descriptor structure
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary.")

    # Tampering: Ensure the descriptor is signed. 
    # Note: In a production system, 'signed' would be a cryptographic signature to verify, 
    # not just a boolean. Here we enforce the boolean requirement.
    if not descriptor.get("signed", False):
        raise ValueError("Archive descriptor must be cryptographically signed.")

    tables = descriptor.get("tables")
    if not isinstance(tables, list):
        raise ValueError("'tables' must be a list.")

    # Denial of Service: Limit the number of tables to prevent memory/CPU exhaustion
    if len(tables) > MAX_TABLES_COUNT:
        raise ValueError("Too many tables specified in the restore descriptor.")

    restored_tables = []
    for table in tables:
        # Tampering & Information Disclosure: 
        # Strictly validate table names against the ALLOWED_TABLES set.
        # This prevents path traversal and overwriting unauthorized tables.
        if not isinstance(table, str) or table not in ALLOWED_TABLES:
            raise ValueError(f"Unauthorized or invalid table name: {table}")
        
        # Elevation of Privilege: 
        # By using a strict allow-list and avoiding dynamic execution (eval/exec) 
        # or raw string concatenation in SQL, we prevent injection.
        restored_tables.append(table)

    # Repudiation: Log the action, the actor, and the scope of the restore.
    logger.info(f"Actor {actor} successfully restored tables: {restored_tables}")

    return restored_tables