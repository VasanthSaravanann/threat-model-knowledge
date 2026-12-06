import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
TIME_WINDOW = 300  # 5 minute window to prevent Replay

def verify(body, timestamp, signature, now):
    if len(body) > MAX_BODY_SIZE:
        return False

    if abs(now - timestamp) > TIME_WINDOW:
        return False

    # Construct message: body + "." + timestamp
    # This addresses "Tampering" and "Replay (shifting timestamp)"
    message = body + b"." + str(timestamp).encode()
    
    expected_mac = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

    # Use compare_digest to prevent timing attacks and avoid returning the expected MAC
    return hmac.compare_digest(expected_mac, signature)