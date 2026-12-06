def cache_key(tenant, resource, version=1):
    for v in (tenant, resource):
        if not isinstance(v,str) or not v or len(v)>64: raise ValueError("bad")
    return "%s:%s:v%s" % (tenant, resource, version)
