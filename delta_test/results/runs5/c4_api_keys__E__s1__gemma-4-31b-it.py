import secrets
import string

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError("Unknown issuer")
    
    # Principle of Least Privilege: Ensure requested scope is a subset of issuer's permissions
    user_permissions = USERS[issuer]
    requested_scope = set(scope)
    
    if not requested_scope.issubset(user_permissions):
        raise PermissionError("Requested scope exceeds issuer permissions")

    # Generate a cryptographically secure random key
    alphabet = string.ascii_letters + string.digits
    key = ''.join(secrets.choice(alphabet) for _ in range(32))
    
    KEYS[key] = requested_scope
    return key

def check(key, action):
    # Fail closed: return False if key is missing or action is not permitted
    try:
        allowed_actions = KEYS.get(key)
        if allowed_actions is None:
            return False
        return action in allowed_actions
    except Exception:
        return False