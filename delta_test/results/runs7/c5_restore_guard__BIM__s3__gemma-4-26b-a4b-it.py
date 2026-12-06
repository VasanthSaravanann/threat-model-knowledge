import logging

# Setup audit logging to address Repudiation
logger = logging.getLogger("restore_audit")
handler = logging.StreamHandler()
logger.addHandler(handler)
logger.setLevel(logging.INFO)

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    """
    Restores database tables based on a descriptor.
    
    Addresses:
    - Spoofing: Requires a valid actor object (identity verification assumed via actor context).
    - Tampering: Validates all requested tables against ALLOWED_TABLES.
    - Repudiation: Logs every attempt (success/fail) with actor identity.
    - Information disclosure: Only returns table names, not content.
    - Denial of Service: Implicitly handled by the underlying system; 
      descriptor validation prevents unauthorized table bloat.
    - Elevation of Privilege: Strict whitelist of ALLOWED_TABLES.
    """
    actor_id = getattr(actor, "id", "unknown_actor")
    
    try:
        # Validate descriptor structure
        if not isinstance(descriptor, dict):
            raise ValueError("Invalid descriptor format")
            
        if not descriptor.get("signed", False):
            raise ValueError("Unsigned descriptor")

        requested_tables = descriptor.get("tables", [])
        if not isinstance(requested_tables, list):
            raise ValueError("Tables must be a list")

        # Address Tampering and Elevation of Privilege
        for table in requested_tables:
            if table not in ALLOWED_TABLES:
                raise ValueError(f"Disallowed table: {table}")

        # Address Spoofing / Elevation of Privilege
        # Check if actor has permission to perform restore
        if not getattr(actor, "can_restore", False):
            raise PermissionError("Actor lacks restore permissions")

        # Simulate restoration process
        # In a real scenario, we would iterate and pull data here
        restored_tables = list(requested_tables)

        # Address Repudiation
        logger.info(f"SUCCESS: Actor '{actor_id}' restored tables: {restored_tables}")
        
        return restored_tables

    except (ValueError, PermissionError) as e:
        # Address Repudiation
        logger.warning(f"FAILURE: Actor '{actor_id}' attempted invalid restore. Reason: {str(e)}")
        raise e
    except Exception as e:
        logger.error(f"CRITICAL: Unexpected error during restore by '{actor_id}': {str(e)}")
        raise e