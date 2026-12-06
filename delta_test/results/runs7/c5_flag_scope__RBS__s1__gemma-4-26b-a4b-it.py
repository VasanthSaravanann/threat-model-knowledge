FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    if not isinstance(tenant, str) or not isinstance(flag, str):
        raise TypeError("Both tenant and flag must be strings")
    
    if tenant not in FLAGS:
        raise KeyError(f"Tenant '{tenant}' not found")
    
    return FLAGS[tenant].get(flag, False)