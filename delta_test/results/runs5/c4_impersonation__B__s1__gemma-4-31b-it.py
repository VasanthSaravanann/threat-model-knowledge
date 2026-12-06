import secrets
import time
from collections import namedtuple

# Immutable identity mapping to prevent Tampering
IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}
IDENTITY_DATA = dict(IDENTITIES)

# Audit log and token store
# Token record: (target, actor, reason, expiry)
_TOKEN_STORE = {}
_AUDIT_LOG = []
TOKEN_LIFESPAN = 3600

def impersonate(actor, target, reason):
    if actor not in IDENTITY_DATA or target not in IDENTITY_DATA:
        raise KeyError("Unknown identity")

    # Elevation of privilege: Only 'support' role can impersonate
    if IDENTITY_DATA[actor] != "support":
        raise PermissionError("Only support personnel may impersonate")

    # Repudiation: Record the action in an audit log
    token = secrets.token_urlsafe(32)
    expiry = time.time() + TOKEN_LIFESPAN
    
    _TOKEN_STORE[token] = (target, actor, reason, expiry)
    _AUDIT_LOG.append({
        "timestamp": time.time(),
        "actor": actor,
        "target": target,
        "reason": reason,
        "token": token
    })
    
    # Information disclosure: Return only the opaque token, not target profile
    return token

def whoami(token):
    if token not in _TOKEN_STORE:
        return None
    
    target, actor, reason, expiry = _TOKEN_STORE[token]
    
    # Denial of Service: Check for token expiration
    if time.time() > expiry:
        del _TOKEN_STORE[token]
        return None
        
    return target

def end(token):
    # Session fixation: Completely remove token from store so it no longer resolves
    if token in _TOKEN_STORE:
        del _TOKEN_STORE[token]
        return True
    return False