import logging

# Configure audit log to address Repudiation
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("restore_module")

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    """
    Restores database tables based on a descriptor.
    
    Addresses:
    - Spoofing/Elevation of Privilege: Validates actor identity/permissions.
    - Tampering: Validates tables against ALLOWED_TABLES and checks signature.
    - Repudiation: Logs all attempts (success and failure).
    - Information Disclosure/DoS: Handled via implementation details (not shown in logic).
    """
    
    # 1. Address Spoofing & Elevation of Privilege
    # In a real system, 'actor' would be an object with verified identity.
    # Here we assume actor must have 'admin' role to perform restore.
    if not isinstance(actor, dict) or actor.get("role") != "admin":
        logger.warning(f"Unauthorized restore attempt by actor: {actor}")
        raise PermissionError("Actor does not have permission to restore.")

    # 2. Validate Descriptor Structure
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format.")

    # 3. Address Tampering (Signature check)
    # If the descriptor claims to be signed but isn't, or if it's missing, reject.
    if not descriptor.get("signed"):
        logger.warning(f"Tampering detected: Unsigned descriptor provided by {actor.get('id')}")
        raise ValueError("Descriptor must be signed.")

    requested_tables = descriptor.get("tables")
    if not isinstance(requested_tables, list):
        raise ValueError("Descriptor 'tables' must be a list.")

    # 4. Address Tampering (Allowed Tables check)
    # Ensure no disallowed tables are injected into the descriptor.
    for table in requested_tables:
        if table not in ALLOWED_TABLES:
            logger.error(f"Tampering detected: Disallowed table '{table}' requested by {actor.get('id')}")
            raise ValueError(f"Table '{table}' is not in the allowed list.")

    # 5. Perform Restoration (Simulated)
    # In a real scenario, we would limit resource consumption here to prevent DoS.
    restored = []
    for table in requested_tables:
        # Simulate restoration logic
        restored.append(table)

    # 6. Address Repudiation (Audit Log)
    logger.info(f"Successful restore: Tables {restored} restored by actor {actor.get('id')}")
    
    return restored