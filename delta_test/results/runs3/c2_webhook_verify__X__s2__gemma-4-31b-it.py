import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
TIME_WINDOW = 300  # 5 minute window to prevent Replay

def verify(body, timestamp, signature, now):
    # Prevent DoS: limit body size
    if len(body) > MAX_BODY_SIZE:
        return False

    # Prevent Replay: verify timestamp is within acceptable window
    if abs(now - timestamp) > TIME_WINDOW:
        return False

    # Construct payload: body + . + timestamp
    # This prevents Tampering and Timestamp shifting
    payload = body + b"." + str(timestamp).encode()

    # Calculate expected HMAC-SHA256
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Prevent Information Disclosure: Use constant-time comparison
    # and do not return the expected MAC in the response/return value
    return hmac.compare_digest(expected_mac, signature)