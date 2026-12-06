import hmac
import hashlib

SECRET = b"whsec"
WINDOW = 300  # 5 minutes
seen_nonces = set()

def verify(body, timestamp, nonce, signature, now):
    # Time window check
    if abs(now - timestamp) > WINDOW:
        return False

    # Replay attack check
    if nonce in seen_nonces:
        return False

    # Prepare payload for HMAC
    # body + b"." + str(timestamp) + b"." + nonce.encode()
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    # Calculate expected signature
    expected_hmac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Constant-time comparison to prevent timing attacks
    if hmac.compare_digest(expected_hmac, signature):
        seen_nonces.add(nonce)
        return True
    
    return False