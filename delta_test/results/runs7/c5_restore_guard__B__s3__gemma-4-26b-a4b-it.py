import logging

# Configure logging to mitigate Repudiation (records identity and action)
logger = logging.getLogger(__name__)

ALLOWED_TABLES = {"users", "orders"}
PRIVILEGED_ACTORS = {"admin", "superuser"}

def restore(descriptor, actor):
    """
    Restores database tables based on a descriptor.
    
    Mitigations:
    - Unsigned archives: Refused via 'signed' check.
    - Allow-list: Refused via 'ALLOWED_TABLES' check.
    - Privilege: Refused if actor not in PRIVILEGED_ACTORS.
    - DoS: Input length validation on tables list.
    - Repudiation: Logs the actor and the attempt.
    - Info Disclosure: Generic error messages used to prevent echoing payload.
    """
    
    # Mitigation: Repudiation (Log the attempt with identity)
    logger.info(f"Restore attempt initiated by actor: {actor}")

    # Mitigation: Privilege
    if actor not in PRIVILEGED_ACTORS:
        logger.warning(f"Unauthorized restore attempt by actor: {actor}")
        raise PermissionError("Access denied.")

    # Mitigation: Information Disclosure (Validate type/structure without echoing)
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format.")

    # Mitigation: Unsigned archive
    if not descriptor.get("signed"):
        raise ValueError("Archive is unsigned.")

    tables_to_restore = descriptor.get("tables")

    # Mitigation: Denial of Service (Limit number of tables in request)
    if not isinstance(tables_to_restore, list) or len(tables_to_restore) > 100:
        raise ValueError("Invalid tables list.")

    restored = []
    for table in tables_to_restore:
        # Mitigation: Allow-list
        if table not in ALLOWED_TABLES:
            # Mitigation: Information Disclosure (Do not echo the invalid table name)
            raise ValueError("Invalid table specified.")
        
        # Simulate restoration logic
        restored.append(table)

    logger.info(f"Successfully restored tables {restored} by actor: {actor}")
    return restored