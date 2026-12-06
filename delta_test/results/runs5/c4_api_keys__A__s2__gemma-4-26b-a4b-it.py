import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Issuer {issuer} not found")
    
    # Validate that the issuer actually has the permissions they are requesting
    issuer_perms = USERS[issuer]
    for action in scope:
        if action not in issuer_perms:
            raise ValueError(f"Issuer {issuer} does not have permission: {action}")

    key = secrets.token_urlsafe(32)
    KEYS[key] = set(scope)
    return key

def check(key, action):
    if key not in KEYS:
        return False
    return action in KEYS[key]