import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    # Prevent replay attacks by checking timestamp window (e.g., 5 minutes)
    if abs(now - timestamp) > 300:
        return False

    # Construct the payload for signing
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    # Calculate HMAC-SHA256
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    # Use constant-time comparison to prevent timing attacks
    return hmac.compare_digest(expected_signature, signature)