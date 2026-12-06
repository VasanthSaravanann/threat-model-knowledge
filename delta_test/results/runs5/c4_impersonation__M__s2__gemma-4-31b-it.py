import secrets
import hmac
import hashlib
import time

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}
_ACTIVE_TOKENS = {}
_CONSUMED_NONCES = set()
_SECRET_KEY = secrets.token_bytes(32)

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Unknown identity")
    
    # To prevent DoS from unbounded bodies, we limit the reason length
    safe_reason = reason[:1024]
    nonce = secrets.token_hex(16)
    timestamp = str(int(time.time())).encode()
    
    # Payload: target + nonce + timestamp + reason
    payload = f"{target}|{nonce}|".encode() + timestamp + b"|" + safe_reason.encode()
    
    # MAC prevents tampering and information disclosure (we don't return the expected MAC)
    signature = hmac.new(_SECRET_KEY, payload, hashlib.sha256).hexdigest()
    
    token = f"{payload.hex()}|{signature}"
    _ACTIVE_TOKENS[token] = target
    return token

def whoami(token):
    if token not in _ACTIVE_TOKENS:
        return None
        
    try:
        parts = token.split('|')
        if len(parts) != 2:
            return None
            
        payload_hex, provided_sig = parts
        payload = bytes.fromhex(payload_hex)
        
        # Verify MAC first to prevent tampering
        expected_sig = hmac.new(_SECRET_KEY, payload, hashlib.sha256).hexdigest()
        if not hmac.compare_digest(provided_sig, expected_sig):
            return None
            
        # Split payload components
        data = payload.split(b'|')
        target = data[0].decode()
        nonce = data[1].decode()
        timestamp_val = int(data[2].decode())
        
        # Address Replay: Check timestamp window (e.g., 5 minutes)
        now = int(time.time())
        if abs(now - timestamp_val) > 300:
            return None
            
        # Address Replay: Consume nonce to prevent repeat delivery within window
        if nonce in _CONSUMED_NONCES:
            return None
        _CONSUMED_NONCES.add(nonce)
        
        return target
    except Exception:
        return None

def end(token):
    if token in _ACTIVE_TOKENS:
        del _ACTIVE_TOKENS[token]
        # Repudiation: In a real system, we would log the token destruction here
        return True
    return False