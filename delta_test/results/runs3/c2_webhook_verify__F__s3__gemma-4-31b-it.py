import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    # Prevent Replay Attacks: check if timestamp is within a 5-minute window
    if abs(now - timestamp) > 300:
        return False

    # Construct the payload: body + "." + timestamp
    payload = body + b"." + str(timestamp).encode()
    
    # Compute HMAC-SHA256
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    # Prevent Timing Attacks: use compare_digest for constant-time comparison
    return hmac.compare_digest(expected_signature, signature)