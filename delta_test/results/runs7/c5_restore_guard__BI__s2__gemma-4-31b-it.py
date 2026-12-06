import logging

# Configure basic logging for Repudiation threat
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ALLOWED_TABLES = {"users", "orders"}
MAX_TABLES_LIMIT = 100

def restore(descriptor, actor):
    # Spoofing: Ensure actor is a valid authorized identity (non-empty string/object)
    if not actor or not isinstance(actor, (str, int)):
        raise PermissionError("Invalid or unauthorized actor identity.")

    # Tampering: Validate descriptor structure and types
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary.")

    tables = descriptor.get("tables")
    signed = descriptor.get("signed")

    if not isinstance(tables, list) or not isinstance(signed, bool):
        raise ValueError("Invalid descriptor format.")

    # Denial of Service: Limit the number of tables to prevent memory/CPU exhaustion
    if len(tables) > MAX_TABLES_LIMIT:
        raise ValueError("Too many tables specified in descriptor.")

    # Tampering: Ensure the archive is signed (simulating cryptographic check)
    if not signed:
        raise ValueError("Archive descriptor must be signed.")

    # Tampering & Information Disclosure: 
    # Validate that every table is within the ALLOWED_TABLES set.
    # This prevents path traversal and unauthorized table access.
    restored_tables = []
    for table in tables:
        if not isinstance(table, str) or table not in ALLOWED_TABLES:
            raise ValueError(f"Unauthorized or invalid table name: {table}")
        restored_tables.append(table)

    # Repudiation: Audit log the action
    logger.info(f"Actor {actor} restored tables: {restored_tables}")

    # Elevation of Privilege: 
    # The function returns a validated list of table names. 
    # The actual restoration logic (not implemented here) must use parameterized 
    # queries or safe APIs, not dynamic execution of strings.
    
    return restored_tables