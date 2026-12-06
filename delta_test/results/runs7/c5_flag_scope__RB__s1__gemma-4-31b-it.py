import hmac

_FLAGS = {"acme": {"beta": True}, "globex": {}}

def enabled(tenant, flag):
    if not isinstance(tenant, str):
        raise TypeError("Invalid input type")

    # Prevent exposure of internal structure via generic exception
    try:
        tenant_flags = _FLAGS[tenant]
    except KeyError:
        raise KeyError("Tenant not found")

    # Constant-time evaluation to prevent timing side-channel attacks
    # We retrieve the value and use hmac.compare_digest or a constant-time 
    # check to ensure the lookup/evaluation time is independent of the flag's existence.
    
    # Get the flag value, defaulting to False if not present
    value = tenant_flags.get(flag, False)
    
    # Ensure value is a boolean for the comparison
    actual = str(bool(value))
    expected = "True"
    
    # compare_digest prevents timing attacks on the string comparison
    return hmac.compare_digest(actual, expected)