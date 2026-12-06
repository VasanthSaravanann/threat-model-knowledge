FLAGS = {"acme": {"beta": True}, "globex": {}}
def enabled(tenant, flag):
    if tenant not in FLAGS:
        raise KeyError("unknown tenant")
    return bool(FLAGS[tenant].get(flag, False))
