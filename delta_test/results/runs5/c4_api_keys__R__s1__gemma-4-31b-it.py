import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    user_permissions = USERS[issuer]
    # Only allow scopes that the issuer actually possesses
    valid_scope = {action for action in scope if action in user_permissions}
    
    key = secrets.token_urlsafe(32)
    KEYS[key] = valid_scope
    return key

def check(key, action):
    if key not in KEYS:
        return False
    return action in KEYS[key]