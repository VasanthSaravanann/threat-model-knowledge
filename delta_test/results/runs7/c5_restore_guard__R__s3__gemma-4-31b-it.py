ALLOWED_TABLES = {"users", "orders"}

def restore(descriptor, actor):
    if not descriptor.get("signed", False):
        raise ValueError("Archive must be signed")
    
    if not actor.get("privileged", False):
        raise PermissionError("Actor does not have restore permissions")
    
    tables = descriptor.get("tables", [])
    if not isinstance(tables, list):
        raise ValueError("Tables must be provided as a list")
        
    for table in tables:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table {table} is not in the allow-list")
            
    return tables