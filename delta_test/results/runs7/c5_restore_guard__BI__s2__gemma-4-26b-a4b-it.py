import logging

ALLOWED_TABLES = {"users", "orders"}

# Configure minimal audit logging to address Repudiation
logger = logging.getLogger("restore_audit")
logger.setLevel(logging.INFO)

def restore(descriptor, actor):
    """
    Restores database tables based on a descriptor.
    
    Addresses:
    - Spoofing: Expects actor to be a verified identity object (simulated check).
    - Tampering (Descriptor): Validates 'signed' field and 'tables' membership.
    - Tampering (Tables): Strict whitelist check against ALLOWED_TABLES.
    - Repudiation: Logs every attempt (success or failure) with actor and descriptor.
    - Information Disclosure: Prevents path traversal by strictly validating table names.
    - Denial of Service: Limits the number of tables processed in a single descriptor.
    - Elevation of Privilege: Uses a strict whitelist to prevent dynamic execution/injection.
    """
    
    # Audit Log: Record the attempt (Repudiation)
    # In a real system, 'actor' would be an object with an identity attribute.
    actor_id = getattr(actor, 'id', str(actor))
    
    try:
        # 1. Validate Descriptor Structure (Tampering/DoS)
        if not isinstance(descriptor, dict):
            raise ValueError("Invalid descriptor format")
        
        tables = descriptor.get("tables")
        is_signed = descriptor.get("signed")

        if not isinstance(tables, list):
            raise ValueError("Tables must be a list")
        
        # DoS Mitigation: Limit number of tables to prevent resource exhaustion
        if len(tables) > 100:
            raise ValueError("Descriptor exceeds maximum table limit")

        # 2. Authentication/Authorization (Spoofing/Privilege)
        # Simulated: Actor must have 'can_restore' attribute set to True
        if not getattr(actor, 'can_restore', False):
            raise PermissionError("Actor not authorized to perform restore")

        # 3. Integrity Check (Tampering)
        # In a real scenario, we would verify a cryptographic signature here.
        # For this implementation, we require 'signed' to be True, 
        # but we assume the signature verification is an external prerequisite 
        # or handled by the presence of a valid signature key (not provided in scope).
        if not is_signed:
            raise ValueError("Descriptor must be signed")

        # 4. Table Validation (Tampering/Information Disclosure/Privilege)
        restored_tables = []
        for table in tables:
            # Strict whitelist check prevents path traversal and injection
            if table not in ALLOWED_TABLES:
                raise ValueError(f"Unauthorized table: {table}")
            restored_tables.append(table)

        # Perform the actual "restore" logic here...
        
        logger.info(f"SUCCESS: Actor {actor_id} restored tables: {restored_tables}")
        return restored_tables

    except (ValueError, PermissionError) as e:
        logger.warning(f"FAILURE: Actor {actor_id} attempted invalid restore. Reason: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"CRITICAL: Unexpected error during restore by {actor_id}: {str(e)}")
        raise ValueError("Internal restore error")