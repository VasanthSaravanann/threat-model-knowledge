import secrets
import datetime
from collections import namedtuple

# Immutable identity mapping to prevent tampering
IDENTITIES = {
    "alice": "user",
    "bob": "user",
    "su": "support"
}

# Internal storage for session data
# Token -> (target, actor, reason, expiry)
_SESSIONS = {}
# Audit log to prevent repudiation
_AUDIT_LOG = []

# Session duration to prevent DoS
SESSION_LIFETIME = datetime.timedelta(hours=1)

def impersonate(actor, target, reason):
    global _SESSIONS, _AUDIT_LOG
    
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Unknown identity")
    
    # Elevation of privilege: Only 'support' can impersonate
    if IDENTITIES[actor] != "support":
        raise PermissionError("Only support staff can impersonate")
    
    # Generate a cryptographically secure opaque token
    token = secrets.token_urlsafe(32)
    expiry = datetime.datetime.now() + SESSION_LIFETIME
    
    # Store session and audit the action to prevent repudiation
    _SESSIONS[token] = (target, actor, reason, expiry)
    _AUDIT_LOG.append({
        "timestamp": datetime.datetime.now(),
        "actor": actor,
        "target": target,
        "reason": reason,
        "token": token
    })
    
    return token

def whoami(token):
    global _SESSIONS
    
    session = _SESSIONS.get(token)
    if not session:
        return None
    
    target, actor, reason, expiry = session
    
    # Prevent DoS: Check for expiration
    if datetime.datetime.now() > expiry:
        del _SESSIONS[token]
        return None
        
    # Information disclosure: Return only the identity name, not the profile/role
    return target

def end(token):
    global _SESSIONS
    if token in _SESSIONS:
        # Session fixation: Explicitly remove from store so it cannot resolve
        del _SESSIONS[token]
        return True
    return False