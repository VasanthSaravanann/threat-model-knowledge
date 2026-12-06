import hmac
import hashlib
import secrets

SECRET = b"whsec"
MAX_BODY_SIZE = 1024 * 1024  # 1MB DoS protection
MAX_TIME_DRIFT = 300        # 5 minutes
USED_NONCES = set()          # In-memory nonce cache (Note: Use Redis/DB for production)

def verify(body, timestamp, nonce, signature, now):
    # Denial of Service: Limit body size
    if len(body) > MAX_BODY_SIZE:
        return False

    # Replay: Check timestamp freshness
    if abs(now - timestamp) > MAX_TIME_DRIFT:
        return False

    # Replay: Check nonce freshness (must be unique within window)
    if nonce in USED_NONCES:
        return False

    try:
        # Tampering: Include nonce and timestamp in the payload to prevent swapping
        # Format: body.timestamp.nonce
        payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
        
        expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

        # Information Disclosure: Use constant time comparison and do not return expected_mac
        if hmac.compare_digest(expected_mac, signature):
            USED_NONCES.add(nonce)
            # Repudiation: In a real app, log the successful delivery here
            return True
        
        return False
    except Exception:
        return False