FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    if tenant not in FLAGS:
        raise KeyError(f"Tenant '{tenant}' is unknown.")
    
    return FLAGS[tenant].get(flag, False)