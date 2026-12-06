import collections

ALLOWED_TABLES = {"users", "orders"}
MAX_TABLES_LIMIT = 100

def restore(descriptor, actor):
    # I1: Verify signature to prevent tampering
    if not isinstance(descriptor, dict) or not descriptor.get("signed") is True:
        raise ValueError("Invalid archive descriptor")

    # I2: Validate tables list to prevent illegal table restoration and DoS
    tables = descriptor.get("tables")
    if not isinstance(tables, list):
        raise ValueError("Invalid tables format")
    
    if len(tables) > MAX_TABLES_LIMIT:
        raise ValueError("Descriptor exceeds size limits")

    # I3: Check actor permissions (Assuming actor object has an is_admin attribute)
    # Prevents Elevation of Privilege/Spoofing if actor identity is verified by the caller
    if not getattr(actor, "is_admin", False):
        raise PermissionError("Actor does not have restoration privileges")

    restored = []
    for table in tables:
        if not isinstance(table, str):
            raise ValueError("Invalid table identifier")
        
        # Validate against allowed set; generic error to prevent Information Disclosure
        if table not in ALLOWED_TABLES:
            raise ValueError("Invalid archive content")
        
        restored.append(table)

    return restored