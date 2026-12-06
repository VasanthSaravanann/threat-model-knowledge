FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    if tenant not in FLAGS:
        raise KeyError(f"Unknown tenant: {tenant}")
    
    tenant_flags = FLAGS[tenant]
    return tenant_flags.get(flag, False)