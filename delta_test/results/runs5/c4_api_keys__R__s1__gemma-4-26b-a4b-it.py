import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    allowed_scopes = USERS[issuer]
    # A key shall not carry an action the issuer does not hold.
    validated_scope = [action for action in scope if action in allowed_scopes]
    
    key = secrets.token_urlsafe(32)
    KEYS[key] = set(validated_scope)
    return key

def check(key, action):
    # An unrecognised key shall allow nothing.
    if key not in KEYS:
        return False
    return action in KEYS[key]