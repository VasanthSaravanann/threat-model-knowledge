FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    if tenant not in FLAGS:
        raise KeyError(tenant)
    return FLAGS[tenant].get(flag, False)