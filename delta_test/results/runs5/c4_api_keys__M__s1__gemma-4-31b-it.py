import secrets
import time
from collections import namedtuple

# Tampering: Using a frozen set for USER_PERMS to prevent mutation of identity table
USER_PERMS = {
    "alice": frozenset({"read"}),
    "svc": frozenset({"read", "write"})
}

# Repudiation/Elevation: Store detailed metadata about the token's origin
# Denial of Service: Include an expiry timestamp
TokenMeta = namedtuple("TokenMeta", ["issuer", "scope", "expires_at"])
KEYS = {}

EXPIRY_DURATION = 3600  # 1 hour

def mint(issuer, scope):
    # Elevation of Privilege: Ensure issuer exists and requested scope is within their permissions
    if issuer not in USER_PERMS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    requested_scope = set(scope)
    allowed_scope = USER_PERMS[issuer]
    
    if not requested_scope.issubset(allowed_scope):
        raise PermissionError("Requested scope exceeds issuer permissions")

    # Repudiation: Generate a cryptographically secure token and record the issuer/scope
    key = secrets.token_urlsafe(32)
    expires_at = time.time() + EXPIRY_DURATION
    
    # Information Disclosure: Store only the necessary metadata, not the full user profile
    KEYS[key] = TokenMeta(issuer=issuer, scope=frozenset(scope), expires_at=expires_at)
    
    return key

def check(key, action):
    # Session Fixation: Ensure the token exists in the store
    meta = KEYS.get(key)
    if meta is None:
        return False
    
    # Denial of Service: Check if the token has expired
    if time.time() > meta.expires_at:
        del KEYS[key]
        return False
        
    return action in meta.scope

def revoke(key):
    # Session Fixation: Explicitly remove token from store so it no longer resolves
    if key in KEYS:
        del KEYS[key]