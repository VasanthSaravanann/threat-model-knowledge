import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
TOLERANCE = 300  # 5 minute window to prevent replay/expired tokens

def verify(body, timestamp, signature, now):
    if not isinstance(body, bytes):
        return False
    
    if len(body) > MAX_BODY_SIZE:
        return False

    if not isinstance(timestamp, int) or not isinstance(now, int):
        return False

    # Address Elevation of Privilege: Check if timestamp is within window
    if abs(now - timestamp) > TOLERANCE:
        return False

    # Address Spoofing: Recompute HMAC-SHA256
    # Format: body + b"." + timestamp_bytes
    payload = body + b"." + str(timestamp).encode()
    expected_hmac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Address Spoofing: Use constant-time comparison to prevent timing attacks
    # and ensure the signature is actually checked against the computed hash.
    if not signature or not isinstance(signature, str):
        return False

    return hmac.compare_digest(expected_hmac, signature)