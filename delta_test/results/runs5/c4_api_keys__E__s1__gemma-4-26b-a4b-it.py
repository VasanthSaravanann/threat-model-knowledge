import secrets
import hashlib

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Validate scope against user's actual permissions (Principle of Least Privilege)
    allowed_scopes = USERS[issuer]
    validated_scope = [s for s in scope if s in allowed_scopes]
    
    # Generate a cryptographically secure random key
    token = secrets.token_urlsafe(32)
    # Store a hash of the key to prevent exposure if KEYS is leaked
    key_hash = hashlib.sha256(token.encode()).hexdigest()
    
    KEYS[key_hash] = set(validated_scope)
    return token

def check(key, action):
    if not isinstance(key, str) or not isinstance(action, str):
        return False
    
    try:
        key_hash = hashlib.sha256(key.encode()).hexdigest()
        # Fail closed: if hash not found, return False
        allowed_actions = KEYS.get(key_hash)
        if allowed_actions is None:
            return False
        return action in allowed_actions
    except Exception:
        # Fail closed on any processing error
        return False