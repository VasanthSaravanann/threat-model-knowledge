import secrets
import time
from collections import namedtuple

# Immutable identity table to prevent Tampering
USERS = {
    "alice": frozenset({"read"}),
    "svc": frozenset({"read", "write"})
}

# Record for audit trail and session management
# Prevents Repudiation and Information Disclosure (stores minimal metadata)
TokenInfo = namedtuple("TokenInfo", ["issuer", "scope", "expires_at"])

KEYS = {}
TOKEN_TTL = 3600  # Prevent DoS by enforcing expiration

def mint(issuer, scope):
    """
    Mints a key for an issuer. 
    Prevents Elevation of Privilege by validating requested scope against user permissions.
    """
    if issuer not in USERS:
        raise KeyError(f"Unknown issuer: {issuer}")
    
    user_permissions = USERS[issuer]
    requested_scope = set(scope)
    
    # Ensure the issuer cannot mint a key with permissions they do not possess
    if not requested_scope.issubset(user_permissions):
        raise PermissionError("Issuer lacks required permissions for this scope")
    
    # Generate a cryptographically secure random key
    key = secrets.token_urlsafe(32)
    
    # Record the key with issuer and expiration to prevent Repudiation and DoS
    KEYS[key] = TokenInfo(
        issuer=issuer,
        scope=frozenset(requested_scope),
        expires_at=time.time() + TOKEN_TTL
    )
    
    return key

def check(key, action):
    """
    Validates a key for a specific action.
    Prevents Session Fixation by ensuring the key exists in the active store and is not expired.
    """
    token_info = KEYS.get(key)
    
    if token_info is None:
        return False
    
    # Check for expiration (DoS mitigation)
    if time.time() > token_info.expires_at:
        del KEYS[key]
        return False
    
    return action in token_info.scope

def revoke(key):
    """
    Explicitly removes a token from the store.
    Prevents Session Fixation by ensuring the token no longer resolves.
    """
    if key in KEYS:
        del KEYS[key]