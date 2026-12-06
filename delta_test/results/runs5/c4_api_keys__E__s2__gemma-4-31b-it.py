import secrets

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    user_permissions = USERS[issuer]
    # Principle of least privilege: key scope cannot exceed user permissions
    effective_scope = {action for action in scope if action in user_permissions}
    
    # Generate a secure random token
    key_string = secrets.token_urlsafe(32)
    KEYS[key_string] = effective_scope
    
    return key_string

def check(key, action):
    # Fail closed: deny by default if key is missing or action is not in scope
    permissions = KEYS.get(key)
    if permissions is None:
        return False
    
    return action in permissions