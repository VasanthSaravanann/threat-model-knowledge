ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    if not isinstance(descriptor.get("signed"), bool) or not descriptor["signed"]:
        raise ValueError("Invalid signature status")

    tables_to_restore = descriptor.get("tables")
    if not isinstance(tables_to_restore, list):
        raise ValueError("Invalid tables format")

    if len(tables_to_restore) > 100:
        raise ValueError("Invalid descriptor size")

    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            raise ValueError("Invalid table specified")

    if not isinstance(actor, str) or actor != "authorized_admin":
        raise PermissionError("Unauthorized actor")

    restored = []
    for table in tables_to_restore:
        restored.append(table)
    
    return restored