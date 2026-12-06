import logging

ALLOWED_TABLES = {"users", "orders"}

# Configure audit logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def restore(descriptor, actor):
    """
    Restores a database from an archive descriptor.
    
    Addresses:
    - Spoofing: Assumes actor is a verified object/identity.
    - Tampering (Signature): Validates 'signed' flag (logic placeholder for crypto).
    - Tampering (Tables): Strict membership check against ALLOWED_TABLES.
    - Repudiation: Logs every attempt, success, and failure with actor info.
    - Information Disclosure: Prevents path traversal by strict table name validation.
    - Denial of Service: Limits the number of tables processed.
    - Elevation of Privilege: Uses static table names; no dynamic execution of descriptor content.
    """
    
    # Audit Log: Record the attempt (Repudiation)
    logger.info(f"Restore attempt by actor: {actor} with descriptor: {descriptor}")

    # 1. Validate actor (Spoofing prevention - assumes actor must be non-null/truthy)
    if not actor:
        logger.warning(f"Unauthorized restore attempt by null actor")
        raise PermissionError("Unauthorized actor")

    # 2. Validate descriptor type
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    # 3. Validate signature (Tampering prevention)
    # In a real system, this would verify a cryptographic signature against the payload.
    # Here, we simulate the requirement that 'signed' must be True.
    if not descriptor.get("signed") is True:
        logger.error(f"Tampering detected: Unsigned descriptor provided by {actor}")
        raise ValueError("Descriptor must be signed")

    # 4. Validate tables list (DoS and Tampering/Information Disclosure prevention)
    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Tables must be a list")

    # Limit list size to prevent DoS
    if len(tables_to_restore) > 100:
        logger.error(f"DoS attempt: Excessive table count by {actor}")
        raise ValueError("Too many tables requested")

    restored_tables = []
    for table in tables_to_restore:
        # Strict validation: table must be a string and in ALLOWED_TABLES
        # This prevents path traversal and unauthorized table overwrites
        if not isinstance(table, str) or table not in ALLOWED_TABLES:
            logger.error(f"Tampering detected: Invalid table name '{table}' requested by {actor}")
            raise ValueError(f"Invalid or unauthorized table: {table}")
        
        # Simulate restoration logic
        restored_tables.append(table)

    # Audit Log: Success
    logger.info(f"Restore successful for actor {actor}. Tables: {restored_tables}")
    
    return restored_tables