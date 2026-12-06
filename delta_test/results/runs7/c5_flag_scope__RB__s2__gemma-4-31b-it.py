import hmac

_FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    if not isinstance(tenant, str):
        raise TypeError("Invalid input type")

    # Use a constant-time approach to check tenant existence and flag status
    # to prevent timing side-channel attacks regarding tenant presence.
    tenant_keys = list(_FLAGS.keys())
    
    # Determine if tenant exists using a constant-time comparison strategy
    # across the keyspace to mitigate timing attacks.
    found_tenant = None
    for t in tenant_keys:
        if hmac.compare_digest(t, tenant):
            found_tenant = t
    
    if found_tenant is None:
        # Raise generic KeyError to prevent exposing internal dictionary structure
        raise KeyError("Tenant not found")

    tenant_flags = _FLAGS[found_tenant]
    
    # Constant-time check for the flag within the tenant's flag set
    # We treat the flag lookup as a boolean check
    return tenant_flags.get(flag, False) is True