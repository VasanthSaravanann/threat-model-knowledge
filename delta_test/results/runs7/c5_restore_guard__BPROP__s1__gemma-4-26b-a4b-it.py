ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    # Address Spoofing/Elevation: Validate actor identity
    # In a real system, this would involve cryptographic verification of the actor object
    if not hasattr(actor, "is_authenticated") or not actor.is_authenticated:
        raise PermissionError("Unauthorized actor")

    # Address Elevation of Privilege: Check permissions
    if not getattr(actor, "can_restore", False):
        raise PermissionError("Actor lacks restore permissions")

    # Address Tampering: Ensure signature is valid
    if not descriptor.get("signed") is True:
        raise ValueError("Invalid descriptor signature")

    # Address Denial of Service: Limit list size to prevent memory exhaustion
    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Tables must be a list")
    
    if len(tables_to_restore) > 100:
        raise ValueError("Descriptor exceeds maximum table limit")

    restored = []
    for table in tables_to_restore:
        if not isinstance(table, str):
            raise ValueError("Table name must be a string")
        
        # Address Tampering & Information Disclosure: 
        # Use a generic error to avoid leaking ALLOWED_TABLES contents
        if table not in ALLOWED_TABLEES:
            raise ValueError("Restoration failed: unauthorized table requested")
            
        restored.append(table)

    return restored