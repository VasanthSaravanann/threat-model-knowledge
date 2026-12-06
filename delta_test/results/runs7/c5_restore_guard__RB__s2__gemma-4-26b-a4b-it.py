ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    if not descriptor.get("signed") is True:
        raise ValueError("Invalid digital signature")

    if "tables" not in descriptor or not isinstance(descriptor["tables"], list):
        raise ValueError("Malformed descriptor schema")

    if not isinstance(actor, dict) or not actor.get("authorized") is True:
        raise PermissionError("Actor lacks required authorization")

    tables_to_restore = []
    for table in descriptor["tables"]:
        if not isinstance(table, str):
            raise ValueError("Table name must be a string")
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Unauthorized table access attempt: {table}")
        tables_to_restore.append(table)

    return tables_to_restore