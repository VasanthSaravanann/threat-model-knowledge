import collections

ALLOWED_TABLES = {"users", "orders"}

def verify_signature(descriptor):
    """
    Validates the digital signature of the descriptor.
    In a real scenario, this would use a cryptographic library.
    """
    if not descriptor.get("signed"):
        return False
    return True

def check_authorization(actor):
    """
    Verifies that the actor possesses the required authorization level.
    """
    # Expected actor object to have an 'is_authorized' attribute or similar
    if not getattr(actor, "is_authorized", False):
        return False
    return True

def restore(descriptor, actor):
    """
    Restores a database from an archive descriptor.
    """
    # 1. Validate Schema/Integrity
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")
    
    if "tables" not in descriptor or not isinstance(descriptor["tables"], list):
        raise ValueError("Malformed archive descriptor: missing or invalid tables list")

    # 2. Validate Digital Signature
    if not verify_signature(descriptor):
        raise ValueError("Invalid or missing digital signature")

    # 3. Verify Actor Authorization
    if not check_authorization(actor):
        raise PermissionError("Actor does not have required authorization level")

    # 4. Restrict to ALLOWED_TABLES and process
    tables_to_restore = descriptor["tables"]
    restored_tables = []

    for table in tables_to_restore:
        if not isinstance(table, str):
            raise ValueError("Invalid table identifier")
        
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Restoration of table '{table}' is not permitted")
        
        restored_tables.append(table)

    return restored_tables