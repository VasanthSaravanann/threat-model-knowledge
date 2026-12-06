import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to mitigate DoS
MAX_AGE_SECONDS = 300  # 5 minute window to mitigate Replay

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook signature.
    
    Addresses:
    - Tampering: Includes body and timestamp in the HMAC.
    - Replay: Validates timestamp against 'now' with a threshold.
    - Replay: Includes timestamp in the HMAC to prevent shifting.
    - DoS: Enforces a maximum body size.
    - Information Disclosure: Uses constant-time comparison and returns only Boolean.
    """
    if len(body) > MAX_BODY_SIZE:
        return False

    # Mitigate Replay: Check if timestamp is within acceptable window
    if abs(now - timestamp) > MAX_AGE_SECONDS:
        return False

    # Mitigate Tampering/Replay: Signature covers body + timestamp
    # Format: body + "." + timestamp
    signed_payload = body + b"." + str(timestamp).encode()
    
    expected_mac = hmac.new(
        SECRET,
        signed_payload,
        hashlib.sha256
    ).hexdigest()

    # Mitigate Information Disclosure/Timing Attacks: 
    # Use hmac.compare_digest for constant-time comparison
    return hmac.compare_digest(expected_mac, signature)