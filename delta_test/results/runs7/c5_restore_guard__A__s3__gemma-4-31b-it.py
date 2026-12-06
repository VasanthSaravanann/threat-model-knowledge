def restore(descriptor, actor):
    if not isinstance(descriptor, dict) or "tables" not in descriptor or "signed" not in descriptor:
        raise ValueError("Invalid descriptor format")
    
    if not descriptor["signed"]:
        raise ValueError("Descriptor is not signed")

    tables_to_restore = descriptor["tables"]
    if not isinstance(tables_to_restore, list):
        raise ValueError("Tables must be a list")

    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not allowed")

    if actor != "admin":
        raise PermissionError("Actor does not have permission to restore")

    return tables_to_restore

ALLOWED_TABLES = {"users", "orders"}