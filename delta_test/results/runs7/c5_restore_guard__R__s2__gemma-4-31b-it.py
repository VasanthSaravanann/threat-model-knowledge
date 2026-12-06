ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not actor.get("privileged", False):
        raise PermissionError("Actor is not privileged")

    if not descriptor.get("signed", False):
        raise ValueError("Archive is unsigned")

    tables_to_restore = descriptor.get("tables", [])
    
    if not isinstance(tables_to_restore, list):
        raise ValueError("Tables must be provided as a list")

    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not in the allow-list")

    return tables_to_restore