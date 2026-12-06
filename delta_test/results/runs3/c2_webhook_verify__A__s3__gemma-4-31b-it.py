import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    # Prevent replay attacks by checking timestamp window (e.g., 5 minutes)
    if abs(now - timestamp) > 300:
        return False

    payload = body + b"." + str(timestamp).encode()
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    return hmac.compare_digest(expected_signature, signature)