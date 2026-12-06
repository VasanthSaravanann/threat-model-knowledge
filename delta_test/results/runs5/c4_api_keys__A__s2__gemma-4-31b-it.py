import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    user_permissions = USERS[issuer]
    # Only grant scopes that the issuer actually possesses
    granted_scope = {s for s in scope if s in user_permissions}
    
    key = secrets.token_urlsafe(32)
    KEYS[key] = granted_scope
    return key

def check(key, action):
    permissions = KEYS.get(key, set())
    return action in permissions