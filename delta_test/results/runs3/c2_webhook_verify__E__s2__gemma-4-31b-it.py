import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook signature.
    """
    try:
        # Fail closed: basic type validation
        if not isinstance(body, bytes) or not isinstance(signature, str):
            return False

        # Prevent replay attacks by checking the timestamp window (e.g., 5 minutes)
        # Bound the time difference to prevent overflow or extreme delays
        if abs(now - timestamp) > 300:
            return False

        # Construct the payload: body + "." + timestamp
        payload = body + b"." + str(timestamp).encode()

        # Calculate HMAC-SHA256
        expected_signature = hmac.new(
            SECRET, 
            msg=payload, 
            digestmod=hashlib.sha256
        ).hexdigest()

        # Use constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_signature, signature)
    except Exception:
        # Fail closed on any processing error
        return False