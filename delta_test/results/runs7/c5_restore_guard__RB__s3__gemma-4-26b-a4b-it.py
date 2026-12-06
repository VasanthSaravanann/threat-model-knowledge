ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    if not descriptor.get("signed") is True:
        raise ValueError("Invalid digital signature")

    if "tables" not in descriptor or not isinstance(descriptor["tables"], list):
        raise ValueError("Malformed archive descriptor")

    if not isinstance(actor, dict) or actor.get("role") != "admin":
        raise PermissionError("Actor lacks required authorization level")

    tables_to_restore = []
    for table in descriptor["tables"]:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Unauthorized table access: {table}")
        tables_to_restore.append(table)

    return tables_to_restore