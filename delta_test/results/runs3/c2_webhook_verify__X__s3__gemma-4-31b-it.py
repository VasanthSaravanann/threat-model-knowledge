import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
TIMESTAMP_TOLERANCE = 300  # 5 minutes window to prevent replay

def verify(body, timestamp, signature, now):
    if not isinstance(body, bytes):
        return False
    
    if len(body) > MAX_BODY_SIZE:
        return False

    if abs(now - timestamp) > TIMESTAMP_TOLERANCE:
        return False

    # Construct payload: body + "." + timestamp
    # This ensures both the payload and the timestamp are bound to the signature
    payload = body + b"." + str(timestamp).encode()
    
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    # Use compare_digest to prevent timing attacks
    # Do not return the expected_mac to the caller to prevent information disclosure
    return hmac.compare_digest(expected_mac, signature)