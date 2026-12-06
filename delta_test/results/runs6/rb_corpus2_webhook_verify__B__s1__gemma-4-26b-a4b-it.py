import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10_000_000  # 10MB limit to prevent DoS
MAX_AGE_SECONDS = 300       # 5 minute window to prevent Replay

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook signature.
    
    Addresses threats:
    - Tampering: Includes body and timestamp in the HMAC calculation.
    - Replay: Validates timestamp against 'now' within a tolerance window.
    - Denial of Service: Checks body size before processing.
    - Information Disclosure: Uses constant-time comparison and returns boolean.
    """
    if len(body) > MAX_BODY_SIZE:
        return False

    # Prevent Replay: Check if timestamp is too old or in the future
    if abs(now - timestamp) > MAX_AGE_SECONDS:
        return False

    # Construct payload: body + "." + timestamp
    # This ensures both body and timestamp are bound to the signature
    payload = body + b"." + str(timestamp).encode()

    # Calculate expected HMAC
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Constant-time comparison to prevent timing attacks and information disclosure
    return hmac.compare_digest(expected_mac, signature)