import collections

ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary")
    
    if "tables" not in descriptor or not isinstance(descriptor["tables"], list):
        raise ValueError("Descriptor must contain a list of tables")
    
    if not descriptor.get("signed", False):
        raise ValueError("Descriptor is not signed")

    # Assuming actor is a dictionary or object with a 'role' or 'permissions' attribute.
    # Based on standard security patterns, we check if the actor has administrative privileges.
    # If actor is None or lacks a specific permission, raise PermissionError.
    if not getattr(actor, 'can_restore', False) and not (isinstance(actor, dict) and actor.get('can_restore')):
        raise PermissionError("Actor does not have permission to restore")

    restored_tables = []
    for table in descriptor["tables"]:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not allowed for restoration")
        restored_tables.append(table)
        
    return restored_tables