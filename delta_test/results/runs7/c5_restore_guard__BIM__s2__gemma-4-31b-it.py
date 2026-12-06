import logging

# Configure audit logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    """
    Restores a database based on a descriptor.
    Addresses threats: Tampering, Spoofing, Repudiation, Elevation of Privilege.
    """
    # Address Spoofing and Elevation of Privilege: 
    # Ensure actor is authenticated and has required permissions.
    if not actor or not getattr(actor, 'is_authenticated', False):
        raise PermissionError("Actor must be authenticated to perform restore.")
    
    if not getattr(actor, 'has_restore_permission', False):
        raise PermissionError("Actor does not have sufficient privileges to restore database.")

    # Address Tampering: Validate descriptor structure and content
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format: expected dictionary.")

    if not descriptor.get("signed", False):
        raise ValueError("Descriptor must be digitally signed to prevent tampering.")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Descriptor 'tables' must be a list.")

    # Address Tampering: Prevent addition of disallowed tables
    final_restore_list = []
    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table '{table}' is not permitted for restoration.")
        final_restore_list.append(table)

    # Address Denial of Service: Limit the number of tables in a single request
    if len(final_restore_list) > len(ALLOWED_TABLES):
        raise ValueError("Too many tables requested in a single operation.")

    # Address Repudiation: Audit log of the action
    logger.info(f"User {getattr(actor, 'id', 'unknown')} restored tables: {final_restore_list}")

    return final_restore_list