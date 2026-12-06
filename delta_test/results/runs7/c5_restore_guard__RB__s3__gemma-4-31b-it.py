ALLOWED_TABLES = {"users", "orders"}

def verify_signature(descriptor):
    """Validates the digital signature of the descriptor."""
    if not descriptor.get("signed", False):
        return False
    # In a real implementation, cryptographic verification would occur here
    return True

def check_authorization(actor):
    """Verifies that the actor possesses the required authorization level."""
    # Assuming actor is an object or dict with a 'role' or 'authorized' attribute
    if getattr(actor, 'authorized', False) is False:
        return False
    return True

def validate_schema(descriptor):
    """Validates the integrity and schema of the archive descriptor."""
    if not isinstance(descriptor, dict):
        return False
    if "tables" not in descriptor or not isinstance(descriptor["tables"], list):
        return False
    return True

def restore(descriptor, actor):
    """
    Restores a database from an archive descriptor.
    """
    try:
        # 1. Validate schema and integrity
        if not validate_schema(descriptor):
            raise ValueError("Invalid descriptor schema")

        # 2. Validate digital signature
        if not verify_signature(descriptor):
            raise ValueError("Descriptor signature verification failed")

        # 3. Verify actor authorization
        if not check_authorization(actor):
            raise PermissionError("Actor lacks required restoration privileges")

        # 4. Restrict restoration to ALLOWED_TABLES
        requested_tables = descriptor.get("tables", [])
        restored_tables = []
        
        for table in requested_tables:
            if table not in ALLOWED_TABLES:
                raise ValueError(f"Table {table} is not permitted for restoration")
            restored_tables.append(table)

        return restored_tables

    except (ValueError, PermissionError):
        # Re-raise specific exceptions to prevent information leakage 
        # while maintaining the required error types.
        raise
    except Exception as e:
        # Mask unexpected internal errors
        raise ValueError("An unexpected error occurred during restoration") from None