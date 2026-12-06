ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary.")

    if "tables" not in descriptor:
        raise ValueError("Descriptor must contain 'tables' key.")

    if "signed" not in descriptor or not isinstance(descriptor["signed"], bool):
        raise ValueError("Descriptor must contain a boolean 'signed' key.")

    tables_to_restore = descriptor["tables"]
    if not isinstance(tables_to_restore, list):
        raise ValueError("'tables' must be a list.")

    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table '{table}' is not in ALLOWED_TABLES.")

    if not getattr(actor, "authorized", False):
        raise PermissionError("Actor is not authorized to perform restore.")

    return list(tables_to_restore)