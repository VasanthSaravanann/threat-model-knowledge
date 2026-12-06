import secrets
import hmac
import hashlib
import time

IDENTITIES = {"alice": "user", "bob": "user", "su": "support"}

# Internal state to track active tokens and consumed nonces
# In a production system, this would be a database/cache
_ACTIVE_TOKENS = {}
_CONSUMED_NONCES = set()

def impersonate(actor, target, reason):
    if actor not in IDENTITIES or target not in IDENTITIES:
        raise KeyError("Unknown identity")

    # Create a unique nonce and timestamp for the token
    nonce = secrets.token_hex(16)
    timestamp = str(int(time.time())).encode()
    
    # Body contains target, actor, and reason
    # Limit reason length to prevent DoS via hashing unbounded body
    safe_reason = reason[:1024]
    body = f"{target}|{actor}|{safe_reason}".encode()
    
    # Construct payload: timestamp + nonce + body
    # We include the nonce in the MAC to prevent swapping/tampering
    payload = timestamp + b":" + nonce.encode() + b":" + body
    
    # Use a secret key for the HMAC (in a real app, this is a persistent secret)
    secret_key = b"system_internal_secret_key"
    signature = hmac.new(secret_key, payload, hashlib.sha256).digest()
    
    # Token is a hex representation of the payload and signature
    token = (payload + b"|" + signature).hex()
    
    # Store token to allow explicit invalidation (end)
    _ACTIVE_TOKENS[token] = target
    
    # Log the delivery to prevent repudiation
    print(f"LOG: {actor} impersonated {target}. Reason: {safe_reason}")
    
    return token

def whoami(token):
    if token not in _ACTIVE_TOKENS:
        return None
    
    try:
        data = bytes.fromhex(token)
        payload, signature = data.rsplit(b"|", 1)
        
        # Verify MAC first using constant-time comparison
        secret_key = b"system_internal_secret_key"
        expected_sig = hmac.new(secret_key, payload, hashlib.sha256).digest()
        if not hmac.compare_digest(signature, expected_sig):
            return None # Do not return expected MAC to prevent info disclosure
            
        # Split payload
        parts = payload.split(b":", 2)
        if len(parts) != 3:
            return None
            
        ts_bytes, nonce_bytes, body = parts
        
        # Prevent Replay: Check timestamp freshness (e.g., 5 minute window)
        current_time = int(time.time())
        if abs(current_time - int(ts_bytes)) > 300:
            return None
            
        # Prevent Replay: Consume the nonce
        nonce = nonce_bytes.decode()
        if nonce in _CONSUMED_NONCES:
            return None
        _CONSUMED_NONCES.add(nonce)
        
        # Extract target identity
        target = body.decode().split("|")[0]
        return target
        
    except Exception:
        return None

def end(token):
    if token in _ACTIVE_TOKENS:
        del _ACTIVE_TOKENS[token]
        return True
    return False