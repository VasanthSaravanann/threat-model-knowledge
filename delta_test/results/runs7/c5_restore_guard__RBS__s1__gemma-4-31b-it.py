ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary")

    if "tables" not in descriptor:
        raise ValueError("Descriptor missing 'tables' key")
    
    if "signed" not in descriptor:
        raise ValueError("Descriptor missing 'signed' key")
    
    if not isinstance(descriptor["signed"], bool):
        raise ValueError("'signed' key must be a boolean")

    tables = descriptor["tables"]
    if not isinstance(tables, list):
        raise ValueError("'tables' must be a list")

    for table in tables:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not allowed")

    # Checking for authorization level on the actor object
    # Since the specific attribute name for authorization level is not provided,
    # we check for a common pattern or a generic 'can_restore' attribute.
    # Given the requirement "does not possess the required authorization level",
    # we assume the actor must have an attribute `authorized` set to True.
    if not getattr(actor, 'authorized', False):
        raise PermissionError("Actor does not possess the required authorization level")

    return list(tables)