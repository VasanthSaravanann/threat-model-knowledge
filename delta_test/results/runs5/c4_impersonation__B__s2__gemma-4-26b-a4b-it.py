import uuid
import secrets
import time

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}
_LOG = []
_TOKENS = {}
_TOKEN_TTL = 3600

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Unknown identity")
    
    if IDENTITIES[actor] != "support":
        raise PermissionError("Only support can impersonate")

    token = secrets.token_urlsafe(32)
    expiry = time.time() + _TOKEN_TTL
    
    _TOKENS[token] = {
        "identity": target,
        "expires_at": expiry
    }
    
    _LOG.append({
        "timestamp": time.time(),
        "actor": actor,
        "target": target,
        "reason": reason,
        "token_id": token[:8]
    })
    
    return token

def whoami(token):
    session = _TOKENS.get(token)
    if not session:
        raise ValueError("Invalid or expired token")
    
    if time.time() > session["expires_at"]:
        end(token)
        raise ValueError("Token expired")
        
    return session["identity"]

def end(token):
    if token in _TOKENS:
        del _TOKENS[token]
        return True
    return False

def get_audit_log():
    return list(_LOG)