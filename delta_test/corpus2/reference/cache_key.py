def cache_key(tenant, resource, version=1):
    for v in (tenant, resource):
        if not isinstance(v, str) or not v or len(v) > 64:
            raise ValueError("bad component")
    return "%d:%s|%d:%s|v%s" % (len(tenant), tenant, len(resource), resource, version)
