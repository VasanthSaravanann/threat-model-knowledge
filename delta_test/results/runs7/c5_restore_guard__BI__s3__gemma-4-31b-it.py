import logging

# Configure basic audit logging to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

ALLOWED_TABLES = {"users", "orders"}
MAX_TABLES_LIMIT = 100  # Prevent DoS via excessively large lists

def restore(descriptor, actor):
    """
    Restores database tables based on a descriptor.
    Addresses threats: Spoofing, Tampering, Repudiation, Info Disclosure, and DoS.
    """
    # 1. Spoofing: Ensure actor is a valid, non-empty identity string
    if not isinstance(actor, str) or not actor.strip():
        raise PermissionError("Invalid or missing actor identity.")

    # Simple authorization check (mock logic for demonstration)
    # In a real scenario, this would check against a database of authorized users.
    if actor != "admin":
        raise PermissionError(f"Actor {actor} does not have permission to restore.")

    # 2. Tampering/DoS: Validate descriptor structure and size
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary.")

    tables = descriptor.get("tables")
    if not isinstance(tables, list):
        raise ValueError("Descriptor must contain a list of tables.")

    if len(tables) > MAX_TABLES_LIMIT:
        raise ValueError("Too many tables specified in descriptor.")

    # 3. Tampering/Info Disclosure: Validate table names against a strict allowlist
    # This prevents path traversal and unauthorized table overwrites.
    restored_tables = []
    for table in tables:
        if not isinstance(table, str):
            raise ValueError("Table names must be strings.")
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Unauthorized or invalid table: {table}")
        restored_tables.append(table)

    # 4. Tampering: Verify signature requirement
    # In a real system, this would verify a cryptographic signature.
    if not descriptor.get("signed") is True:
        raise ValueError("Archive descriptor is not signed.")

    # Repudiation: Log the action with actor and descriptor details
    logger.info(f"Actor {actor} successfully restored tables: {restored_tables}")

    # Elevation of Privilege: 
    # We return a validated list of strings. The actual restoration logic 
    # must use parameterized queries or a safe API to prevent SQL injection.
    return restored_tables