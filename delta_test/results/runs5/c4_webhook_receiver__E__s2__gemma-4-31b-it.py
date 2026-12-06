import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies a signed webhook request.
    """
    try:
        # Basic input validation
        if not all([isinstance(body, bytes), isinstance(timestamp, int), 
                    isinstance(now, int), isinstance(nonce, str), isinstance(signature, str)]):
            return False

        # Prevent replay attacks by checking timestamp window (e.g., 5 minutes)
        if abs(now - timestamp) > 300:
            return False

        # Construct the payload for HMAC
        # Format: body + b"." + str(timestamp) + b"." + nonce.encode()
        payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()

        # Compute the expected signature
        expected_signature = hmac.new(
            SECRET,
            payload,
            hashlib.sha256
        ).hexdigest()

        # Use compare_digest to prevent timing attacks
        return hmac.compare_digest(expected_signature, signature)

    except Exception:
        # Fail closed on any unexpected error
        return False