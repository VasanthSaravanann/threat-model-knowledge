import logging

ALLOWED_TABLES = {"users", "orders"}
MAX_DESCRIPTOR_SIZE = 4096  # Prevent DoS from unbounded input lengths

logger = logging.getLogger(__name__)

def restore(descriptor, actor):
    # Prevent DoS: check input size
    if not isinstance(descriptor, dict) or len(str(descriptor)) > MAX_DESCRIPTOR_SIZE:
        raise ValueError("Invalid descriptor size or type")

    # Prevent Repudiation: log the operation with calling identity
    logger.info(f"Restore operation attempted by actor: {actor}")

    # Prevent Privilege Escalation: check if actor is privileged
    # Assuming actor object has an 'is_privileged' attribute or similar logic
    if not getattr(actor, 'is_privileged', False):
        logger.warning(f"Unauthorized restore attempt by actor: {actor}")
        raise PermissionError("Actor lacks required privileges")

    # Prevent unsigned archive restore
    if not descriptor.get("signed", False):
        # Prevent Information Disclosure: generic error message
        raise ValueError("Archive security verification failed")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Invalid archive format")

    restored = []
    for table in tables_to_restore:
        # Prevent restoration of tables outside the allow-list
        if table not in ALLOWED_TABLES:
            # Prevent Information Disclosure: do not echo the invalid table name
            raise ValueError("Archive contains unauthorized table references")
        restored.append(table)

    logger.info(f"Successfully restored tables: {restored} for actor: {actor}")
    return restored