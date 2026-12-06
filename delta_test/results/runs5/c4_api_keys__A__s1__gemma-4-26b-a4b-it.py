import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Ensure scope is a subset of what the user is actually allowed to do
    allowed_scope = set(scope).intersection(USERS[issuer])
    
    key = secrets.token_urlsafe(32)
    KEYS[key] = allowed_scope
    return key

def check(key, action):
    if key not in KEYS:
        return False
    return action in KEYS[key]