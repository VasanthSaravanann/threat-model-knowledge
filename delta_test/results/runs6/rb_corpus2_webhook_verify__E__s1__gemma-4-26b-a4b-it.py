import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    """
    Verifies the authenticity of an inbound webhook.
    
    Args:
        body (bytes): The raw request body.
        timestamp (int): The timestamp provided in the header.
        signature (str): The hex HMAC-SHA256 signature provided in the header.
        now (int): The current Unix timestamp.

    Returns:
        bool: True if the signature is valid and the timestamp is within a 5-minute window.
    """
    # Prevent replay attacks by ensuring the timestamp is within a 5-minute window (300 seconds)
    if abs(now - timestamp) > 300:
        return False

    try:
        # Construct the signed payload: body + "." + timestamp
        signed_payload = body + b"." + str(timestamp).encode()

        # Compute the HMAC-SHA256 signature
        expected_signature_bytes = hmac.new(
            SECRET,
            signed_payload,
            hashlib.sha256
        ).hexdigest().encode()

        # Use compare_digest to prevent timing attacks
        return hmac.compare_digest(expected_signature_bytes, signature.encode())
    except Exception:
        # Fail closed on any error
        return False