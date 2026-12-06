import secrets
import hashlib
import time

# Immutable identity table to prevent Tampering
USERS = frozenset([
    ("alice", frozenset({"read"})),
    ("svc", frozenset({"read", "write"}))
])
_USER_MAP = dict(USERS)

# Global store for keys
# Structure: {key_hash: {"issuer": str, "scope": set, "expires": float}}
_KEYS = {}

def mint(issuer, scope):
    """
    Mints a new key. 
    Addresses Elevation of Privilege by validating issuer against immutable USERS.
    Addresses Repudiation by recording issuer and scope.
    Addresses DoS by adding an expiration (default 1 hour).
    """
    if issuer not in _USER_MAP:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    # Validate that the requested scope is a subset of the issuer's actual permissions
    # This prevents a user from minting a key with more permissions than they own.
    requested_scope = set(scope)
    if not requested_scope.issubset(_USER_MAP[issuer]):
        raise PermissionError("Cannot mint scope exceeding issuer permissions")

    # Generate a high-entropy random token
    raw_token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(raw_token.encode()).hexdigest()
    
    # Set expiration to prevent DoS (1 hour)
    expiry = time.time() + 3600
    
    _KEYS[token_hash] = {
        "issuer": issuer,
        "scope": requested_scope,
        "expires": expiry
    }
    
    return raw_token

def check(key, action):
    """
    Checks if a key is valid and allows the action.
    Addresses Session Fixation: if key is deleted via end(), it no longer resolves.
    Addresses Information Disclosure: returns only boolean, not user profile.
    """
    if not key:
        return False
        
    token_hash = hashlib.sha256(key.encode()).hexdigest()
    record = _KEYS.get(token_hash)
    
    if not record:
        return False
    
    # Check expiration (DoS mitigation)
    if time.time() > record["expires"]:
        # Cleanup expired key
        del _KEYS[token_hash]
        return False
        
    return action in record["scope"]

def end(key):
    """
    Revokes a key.
    Addresses Session Fixation: ensures the key is removed from the store.
    """
    token_hash = hashlib.sha256(key.encode()).hexdigest()
    if token_hash in _KEYS:
        del _KEYS[token_hash]