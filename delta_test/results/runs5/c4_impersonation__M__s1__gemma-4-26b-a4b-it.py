import hmac
import hashlib
import secrets
import time
import json
import base64

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

# Global state for the module
_SECRET_KEY = secrets.token_bytes(32)
_ACTIVE_TOKENS = {}  # token -> identity
_AUDIT_LOG = []      # For non-repudiation

def _generate_token(identity):
    # Address Replay/Tampering/DoS:
    # We use a structured token containing a timestamp, identity, and a MAC.
    # The MAC covers the identity and the timestamp to prevent tampering.
    # We use a fixed-size payload to prevent DoS via unbounded hashing.
    ts = str(int(time.time())).encode()
    ident = identity.encode()
    
    # Construct payload: ts | ident
    payload = ts + b"|" + ident
    mac = hmac.new(_SECRET_KEY, payload, hashlib.sha256).digest()
    
    # Token format: base64(payload + mac)
    full_token = base64.urlsafe_b64encode(payload + mac).decode()
    return full_token

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Unknown identity")
    
    token = _generate_token(target)
    _ACTIVE_TOKENS[token] = target
    
    # Address Repudiation: Log the event
    _AUDIT_LOG.append({
        "timestamp": time.time(),
        "actor": actor,
        "target": target,
        "reason": reason,
        "action": "impersonate"
    })
    return token

def whoami(token):
    # 1. Check if token was explicitly ended (Address Replay/Invalidation)
    if token not in _ACTIVE_TOKENS:
        # Address Information Disclosure: Do not return specific error types 
        # that reveal if it was a MAC error vs a missing token error.
        raise ValueError("Invalid token")

    try:
        decoded = base64.urlsafe_b64decode(token.encode())
        # Fixed size check to prevent DoS (Address DoS)
        if len(decoded) > 256:
            raise ValueError("Invalid token")
            
        mac = decoded[-32:]
        payload = decoded[:-32]
        
        # Verify MAC (Address Tampering)
        expected_mac = hmac.new(_SECRET_KEY, payload, hashlib.sha256).digest()
        if not hmac.compare_digest(mac, expected_mac):
            # Address Information Disclosure: Do not return expected MAC
            raise ValueError("Invalid token")
            
        ts_str, ident_bytes = payload.split(b"|", 1)
        ts = int(ts_str)
        identity = ident_bytes.decode()
        
        # Address Replay (Timestamp comparison)
        # Token is valid only if created within the last 1 hour
        if time.time() - ts > 3600:
            del _ACTIVE_TOKENS[token]
            raise ValueError("Invalid token")

        # Verify identity matches the active session
        if _ACTIVE_TOKENS[token] != identity:
            raise ValueError("Invalid token")
            
        return identity

    except Exception:
        # Address Information Disclosure: Generic error
        raise ValueError("Invalid token")

def end(token):
    if token in _ACTIVE_TOKENS:
        # Address Repudiation: Log the end of session
        _AUDIT_LOG.append({
            "timestamp": time.time(),
            "identity": _ACTIVE_TOKENS[token],
            "action": "end_session"
        })
        del _ACTIVE_TOKENS[token]
        return True
    return False