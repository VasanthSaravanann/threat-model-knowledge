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

    # Assuming actor has an attribute 'authorized' or a method 'is_authorized()'
    # Given the prompt requirements, we check if actor is authorized.
    # Since the actor structure isn't defined, we check for a standard authorization attribute.
    if not getattr(actor, "authorized", False):
        raise PermissionError("Actor is not authorized to perform restore.")

    return list(tables_to_restore)