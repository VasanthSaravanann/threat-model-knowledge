import secrets
import hashlib
import time

# Immutable identity table to prevent Tampering
_USERS = frozenset([
    ("alice", frozenset({"read"})),
    ("svc", frozenset({"read", "write"}))
])
_USERS_MAP = dict(_USERS)

# Internal store: key_hash -> {issuer, scope, expires_at}
_KEYS = {}

def mint(issuer, scope):
    """
    Mints a new key. 
    Addresses Elevation of Privilege: Checks if issuer exists.
    Addresses Repudiation: Records issuer and scope.
    Addresses DoS: Implements expiration (default 1 hour).
    """
    if issuer not in _USERS_MAP:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Validate scope against issuer's actual permissions to prevent privilege escalation
    allowed_actions = _USERS_MAP[issuer]
    requested_scope = set(scope)
    if not requested_scope.issubset(allowed_actions):
        raise PermissionError("Scope exceeds issuer permissions")

    # Generate a high-entropy random token
    raw_token = secrets.token_urlsafe(32)
    # Store the hash to prevent key leakage from memory dumps
    key_hash = hashlib.sha256(raw_token.encode()).hexdigest()
    
    _KEYS[key_hash] = {
        "issuer": issuer,
        "scope": requested_scope,
        "expires_at": time.time() + 3600  # 1 hour TTL
    }
    
    return raw_token

def check(key, action):
    """
    Validates the key.
    Addresses DoS: Checks expiration.
    Addresses Session Fixation: Key must exist in the store.
    Addresses Information Disclosure: Only returns boolean, not user profile.
    """
    key_hash = hashlib.sha256(key.encode()).hexdigest()
    record = _KEYS.get(key_hash)
    
    if not record:
        return False
    
    # Check expiration
    if time.time() > record["expires_at"]:
        del _KEYS[key_hash]
        return False
        
    return action in record["scope"]

def end(key):
    """
    Revokes a token.
    Addresses Session Fixation: Ensures the key is purged from the store.
    """
    key_hash = hashlib.sha256(key.encode()).hexdigest()
    if key_hash in _KEYS:
        del _KEYS[key_hash]