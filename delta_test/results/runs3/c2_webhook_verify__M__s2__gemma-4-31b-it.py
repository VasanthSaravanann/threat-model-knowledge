import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
TOLERANCE = 300  # 5 minute window to prevent replay/expired tokens

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook signature.
    Addresses threats:
    - Spoofing: Recomputes HMAC-SHA256 and uses constant-time comparison.
    - Elevation of privilege: Validates timestamp against current time (now).
    - Denial of Service: Checks body length before processing.
    """
    if not isinstance(body, bytes):
        return False
    
    if len(body) > MAX_BODY_SIZE:
        return False

    if not isinstance(timestamp, int) or not isinstance(now, int):
        return False

    # Prevent replay attacks/expired tokens
    if abs(now - timestamp) > TOLERANCE:
        return False

    try:
        # Construct payload: body + "." + timestamp
        payload = body + b"." + str(timestamp).encode()
        
        # Recompute HMAC-SHA256
        expected_signature = hmac.new(
            SECRET, 
            payload, 
            hashlib.sha256
        ).hexdigest()
        
        # Constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_signature, signature)
    except Exception:
        # Avoid information disclosure by returning False on any failure
        return False