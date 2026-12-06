import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    user_permissions = USERS[issuer]
    # Ensure key does not carry actions the issuer does not hold
    valid_scope = {action for action in scope if action in user_permissions}
    
    key_string = secrets.token_urlsafe(32)
    KEYS[key_string] = valid_scope
    return key_string

def check(key, action):
    if key not in KEYS:
        return False
    return action in KEYS[key]