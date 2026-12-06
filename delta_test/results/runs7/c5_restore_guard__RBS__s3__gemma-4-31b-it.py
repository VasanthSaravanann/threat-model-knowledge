ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary")

    if "tables" not in descriptor:
        raise ValueError("Descriptor missing 'tables' key")
    
    if "signed" not in descriptor or not isinstance(descriptor["signed"], bool):
        raise ValueError("Descriptor missing 'signed' key or value is not a boolean")

    tables = descriptor["tables"]
    if not isinstance(tables, list):
        raise ValueError("'tables' must be a list")

    for table in tables:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not allowed")

    if not getattr(actor, "can_restore", False):
        raise PermissionError("Actor does not have authorization to restore")

    return list(tables)