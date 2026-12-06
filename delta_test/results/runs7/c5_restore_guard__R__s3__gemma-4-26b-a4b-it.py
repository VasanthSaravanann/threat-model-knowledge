ALLOWED_TABLES = {"users", "orders"}
PRIVILEGED_ACTORS = {"admin", "superuser"}

def restore(descriptor, actor):
    if not isinstance(descriptor, dict):
        raise ValueError("Invalid descriptor format")
    
    if not descriptor.get("signed"):
        raise ValueError("Unsigned archive is not allowed")
    
    if "tables" not in descriptor or not isinstance(descriptor["tables"], list):
        raise ValueError("Descriptor must contain a list of tables")
    
    for table in descriptor["tables"]:
        if table not in ALLOWED_TABLES:
            raise ValueError(f"Table '{table}' is not in the allow-list")
            
    if actor not in PRIVILEGED_ACTORS:
        raise PermissionError("Actor does not have permission to restore")
        
    return descriptor["tables"]