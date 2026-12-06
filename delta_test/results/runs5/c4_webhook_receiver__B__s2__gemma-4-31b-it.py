import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
TIME_WINDOW = 300  # 5 minutes window to prevent indefinite replay

def verify(body, timestamp, nonce, signature, now):
    # Prevent DoS: Bound the input body size
    if len(body) > MAX_BODY_SIZE:
        return False

    # Prevent Replay: Compare timestamp to now
    if abs(now - timestamp) > TIME_WINDOW:
        return False

    # Construct payload: body + . + timestamp + . + nonce
    # This binds the body to the specific nonce and timestamp, preventing tampering/swapping
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    # Calculate expected HMAC-SHA256
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Prevent Information Disclosure: Use constant-time comparison
    # and do not return the expected MAC on failure
    return hmac.compare_digest(expected_mac, signature)