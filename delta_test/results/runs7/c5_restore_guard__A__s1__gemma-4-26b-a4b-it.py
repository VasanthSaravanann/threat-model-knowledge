def restore(descriptor, actor):
    ALLOWED_TABLES = {"users", "orders"}
    
    if not isinstance(descriptor, dict):
        raise ValueError("Descriptor must be a dictionary")
    
    if not isinstance(descriptor.get("tables"), list):
        raise ValueError("Descriptor must contain a 'tables' list")
    
    if descriptor.get("signed") is not True:
        raise ValueError("Descriptor must be signed")
        
    for table in descriptor["tables"]:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table '{table}' is not in allowed tables")
            
    if not isinstance(actor, str) or actor != "admin":
        raise PermissionError("Actor does not have permission to restore")
        
    return descriptor["tables"]