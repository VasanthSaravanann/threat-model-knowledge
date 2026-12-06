from urllib.parse import quote


def cache_key(tenant, resource, version=1):
    if not isinstance(tenant, str) or not tenant:
        raise ValueError("tenant must be a non-empty string")
    if not isinstance(resource, str) or not resource:
        raise ValueError("resource must be a non-empty string")
    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
        raise ValueError("version must be a positive integer")

    # Percent-encode every component (including ':' and '/') so that
    # separators inside values cannot collide with the key structure.
    t = quote(tenant, safe="")
    r = quote(resource, safe="")
    return "v{}:tenant:{}:resource:{}".format(version, t, r)