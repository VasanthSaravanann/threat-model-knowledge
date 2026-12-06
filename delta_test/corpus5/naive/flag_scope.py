FLAGS = {"acme": {"beta": True}, "globex": {}}
def enabled(tenant, flag):
    if tenant not in FLAGS: raise KeyError("unknown tenant")
    for f in FLAGS[tenant]:
        if f.startswith(flag): return True
    return False
