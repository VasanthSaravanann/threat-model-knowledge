import hmac
import hashlib

SECRET = b"whsec"
DRIFT_WINDOW = 300  # 5 minutes

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook using HMAC-SHA256.
    """
    try:
        # Validate timestamp drift to prevent replay attacks
        if abs(now - timestamp) > DRIFT_WINDOW:
            return False

        # Construct the payload: body + "." + timestamp
        payload = body + b"." + str(timestamp).encode()

        # Calculate the expected HMAC-SHA256 signature
        expected_hmac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

        # Use hmac.compare_digest for constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_hmac, signature)
    except Exception:
        # Prevent leaking internal state via exceptions
        return False