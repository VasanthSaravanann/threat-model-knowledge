import logging

ALLOWED_TABLES = {"users", "orders"}
MAX_INPUT_LENGTH = 4096

logger = logging.getLogger(__name__)

def restore(descriptor, actor):
    # Prevent Denial of Service: Bound input length
    if not isinstance(descriptor, dict) or len(str(descriptor)) > MAX_INPUT_LENGTH:
        raise ValueError("Invalid or oversized descriptor")

    # Prevent Information Disclosure: Do not echo payload in errors
    # Mechanism: Refuse unsigned archive
    if not descriptor.get("signed"):
        raise ValueError("Archive signature missing or invalid")

    # Mechanism: Permit restore only to a privileged actor
    if not getattr(actor, "is_privileged", False):
        raise PermissionError("Actor lacks restore privileges")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Invalid tables format")

    restored = []
    for table in tables_to_restore:
        # Mechanism: Refuse table outside the allow-list
        if table not in ALLOWED_TABLES:
            raise ValueError("Unauthorized table requested")
        restored.append(table)

    # Prevent Repudiation: Record operation with calling identity
    actor_id = getattr(actor, "id", "unknown")
    logger.info(f"Restore operation performed by actor {actor_id} for tables: {restored}")

    return restored