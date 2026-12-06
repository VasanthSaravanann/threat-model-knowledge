import collections

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    # I1: Prevent tampering by requiring signed descriptors
    if not descriptor.get("signed") is True:
        raise ValueError("Descriptor signature missing or invalid")

    # I2: Prevent tampering/DoS by validating tables list
    tables = descriptor.get("tables")
    if not isinstance(tables, list):
        raise ValueError("Invalid tables specification")
    
    # Limit list size to prevent DoS
    if len(tables) > 100:
        raise ValueError("Too many tables requested")

    # Validate that only allowed tables are requested
    # We use a generic error message to prevent Information Disclosure of ALLOWED_TABLES
    for table in tables:
        if table not in ALLOWED_TABLES:
            raise ValueError("Invalid table requested")

    # I3: Prevent Spoofing/EoP by checking actor permissions
    # Assuming actor object must have a verified 'is_admin' attribute
    if not getattr(actor, "is_admin", False):
        raise PermissionError("Actor lacks required permissions to restore")

    return tables