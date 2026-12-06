import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Ensure requested scope is a subset of the issuer's permissions
    issuer_perms = USERS[issuer]
    requested_scope = set(scope)
    if not requested_scope.issubset(issuer_perms):
        raise PermissionError("Issuer does not have required permissions for this scope")
    
    key = secrets.token_urlsafe(32)
    KEYS[key] = requested_scope
    return key

def check(key, action):
    if key not in KEYS:
        return False
    return action in KEYS[key]