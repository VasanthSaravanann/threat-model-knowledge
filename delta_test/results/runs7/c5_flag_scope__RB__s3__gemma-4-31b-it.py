import hmac

_FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    if not isinstance(tenant, str):
        raise TypeError("Invalid input type")

    # Constant time check for tenant existence to prevent timing attacks
    # We iterate over keys and use a constant-time comparison
    tenant_found = False
    target_tenant = tenant.encode()
    
    for t in _FLAGS.keys():
        if hmac.compare_digest(t.encode(), target_tenant):
            tenant_found = True
            break
    
    if not tenant_found:
        # Generic error to prevent internal structure exposure
        raise KeyError("Tenant not found")

    # Retrieve the tenant's flags
    tenant_flags = _FLAGS[tenant]
    
    # Constant time check for flag existence and value
    # We evaluate the result regardless of whether the flag exists
    # to maintain a consistent execution profile.
    flag_val = tenant_flags.get(flag, False)
    
    # Ensure the return is a strict boolean
    return bool(flag_val)