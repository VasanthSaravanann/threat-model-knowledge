ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    """
    Restores a database from an archive descriptor.
    """
    # 1. Validate the integrity and schema of the archive descriptor
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")

    if "tables" not in descriptor or "signed" not in descriptor:
        raise ValueError("Descriptor is missing required fields")

    if not isinstance(descriptor["tables"], list):
        raise ValueError("Tables field must be a list")

    # 2. Validate the digital signature of the descriptor
    # In a real scenario, this would involve cryptographic verification.
    if not descriptor.get("signed"):
        raise ValueError("Descriptor is not digitally signed")

    # 3. Verify that the actor possesses the required authorization level
    # Assuming actor object has an 'is_authorized' attribute or method.
    if not getattr(actor, 'is_authorized', False):
        raise PermissionError("Actor does not have permission to restore")

    # 4. Restrict restoration exclusively to ALLOWED_TABLES
    tables_to_restore = descriptor["tables"]
    for table in tables_to_restore:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not allowed for restoration")

    # Process restoration
    restored_tables = []
    try:
        for table in tables_to_restore:
            # Simulate restoration process
            restored_tables.append(table)
    except Exception as e:
        # Handle restoration errors via specific exception types to prevent leakage
        raise RuntimeError("An internal error occurred during the restoration process") from None

    return restored_tables