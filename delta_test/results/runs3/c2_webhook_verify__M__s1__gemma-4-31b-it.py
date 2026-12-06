import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB bound to prevent DoS
TIME_TOLERANCE = 300  # 5 minutes window to prevent replay/expired tokens

def verify(body, timestamp, signature, now):
    # Denial of service: Bound payload size
    if len(body) > MAX_BODY_SIZE:
        return False

    # Elevation of privilege: Compare timestamp to current time
    if abs(now - timestamp) > TIME_TOLERANCE:
        return False

    # Spoofing: Recompute HMAC of body and timestamp
    # Construct payload: body + b"." + timestamp_bytes
    payload = body + b"." + str(timestamp).encode()
    
    expected_hmac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Spoofing: Use constant-time comparison to prevent timing attacks
    # and ensure signature is actually verified against the computed HMAC
    return hmac.compare_digest(expected_hmac, signature)