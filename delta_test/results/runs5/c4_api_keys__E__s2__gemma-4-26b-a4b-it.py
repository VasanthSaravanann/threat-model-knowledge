import secrets
import hashlib

USERS = {"alice": {"read"}, "svc": {"read", "write"}}
KEYS = {}

def mint(issuer, scope):
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Ensure scope is a subset of user's permissions (Least Privilege)
    user_permissions = USERS[issuer]
    allowed_scope = set(scope).intersection(user_permissions)
    
    # Generate a high-entropy random key
    raw_key = secrets.token_urlsafe(32)
    # Store a hash of the key to prevent exposure if KEYS is leaked
    key_hash = hashlib.sha256(raw_key.encode()).hexdigest()
    
    KEYS[key_hash] = {
        "issuer": issuer,
        "scope": allowed_scope
    }
    
    return raw_key

def check(key, action):
    if not isinstance(key, str) or not isinstance(action, str):
        return False
        
    try:
        key_hash = hashlib.sha256(key.encode()).hexdigest()
        if key_hash not in KEYS:
            return False
            
        key_data = KEYS[key_hash]
        return action in key_data["scope"]
    except Exception:
        # Fail closed on any error
        return False