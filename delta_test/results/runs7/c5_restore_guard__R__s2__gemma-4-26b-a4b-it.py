ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")
    
    if not descriptor.get("signed"):
        raise ValueError("Unsigned archive")
    
    tables = descriptor.get("tables")
    if not isinstance(tables, list):
        raise ValueError("Invalid tables format")
    
    for table in tables:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not in the allow-list")
            
    if not getattr(actor, "is_privileged", False):
        raise PermissionError("Actor lacks privileges")
        
    return list(tables)