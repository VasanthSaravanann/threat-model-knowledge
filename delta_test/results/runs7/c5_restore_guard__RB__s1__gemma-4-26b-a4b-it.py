ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    if not isinstance(descriptor.get("tables"), list):
        raise ValueError("Descriptor must contain a list of tables")

    if not descriptor.get("signed") is True:
        raise ValueError("Invalid digital signature")

    if not isinstance(actor, dict) or actor.get("role") != "admin":
        raise PermissionError("Actor lacks required authorization level")

    tables_to_restore = []
    for table in descriptor["tables"]:
        if not isinstance(table, str):
            raise ValueError("Table name must be a string")
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Unauthorized table: {table}")
        tables_to_restore.append(table)

    # Simulated restoration process
    return tables_to_restore