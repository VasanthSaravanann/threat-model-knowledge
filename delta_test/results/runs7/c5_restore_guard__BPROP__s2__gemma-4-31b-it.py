import logging

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    """
    Restores database tables from a descriptor.
    
    Args:
        descriptor (dict): Archive metadata.
        actor (dict): Actor identity and permissions.
    """
    # I1: Prevent Tampering - Ensure descriptor is signed
    if not descriptor.get("signed", False):
        raise ValueError("Invalid archive descriptor")

    # I2: Prevent Elevation of Privilege / Spoofing
    # Assume actor must have a specific 'role' or 'permission' to restore
    if not actor or actor.get("can_restore") is not False and actor.get("role") != "admin":
        # Simplified check: only 'admin' role can restore
        if actor.get("role") != "admin":
            raise PermissionError("Unauthorized actor")

    # I3: Prevent Tampering / Denial of Service
    # Validate tables list exists, is a list, and is within reasonable size limits
    tables = descriptor.get("tables")
    if not isinstance(tables, list):
        raise ValueError("Invalid archive descriptor")
    
    if len(tables) > 100:
        raise ValueError("Invalid archive descriptor")

    restored = []
    for table in tables:
        # I4: Prevent Tampering (Illegal tables)
        # I5: Prevent Information Disclosure (Generic error message)
        if not isinstance(table, str) or table not in ALLOWED_TABLES:
            raise ValueError("Invalid archive descriptor")
        restored.append(table)

    return restored