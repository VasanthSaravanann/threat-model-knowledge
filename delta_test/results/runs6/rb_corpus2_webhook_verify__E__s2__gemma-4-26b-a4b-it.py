import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    """
    Verifies the authenticity of an inbound webhook.
    
    Args:
        body: bytes representing the raw request body.
        timestamp: int representing the timestamp sent in the header.
        signature: hex string representing the HMAC-SHA256 signature.
        now: int representing the current Unix timestamp.
        
    Returns:
        bool: True if the signature is valid and the timestamp is within a 5-minute window.
    """
    # Prevent replay attacks by ensuring the timestamp is within a 5-minute window
    # (300 seconds). Adjust window as per specific security requirements.
    if abs(now - timestamp) > 300:
        return False

    try:
        # Construct the signed payload: body + "." + timestamp
        signed_payload = body + b"." + str(timestamp).encode()

        # Compute the expected HMAC-SHA256 signature
        expected_hmac = hmac.new(
            SECRET,
            signed_payload,
            hashlib.sha256
        ).hexdigest()

        # Use constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_hmac, signature)
    except Exception:
        # Fail closed on any unexpected error
        return False