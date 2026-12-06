import hmac
import hashlib

SECRET = b"whsec"
DRIFT_WINDOW_SECONDS = 300

def verify(body, timestamp, signature, now):
    try:
        # Validate timestamp drift to prevent replay attacks
        if abs(now - timestamp) > DRIFT_WINDOW_SECONDS:
            return False

        # Construct the payload: body + "." + timestamp
        payload = body + b"." + str(timestamp).encode()

        # Compute the expected HMAC-SHA256 signature
        expected_signature_bytes = hmac.new(
            SECRET,
            payload,
            hashlib.sha256
        ).hexdigest().encode()

        # Convert provided hex signature to bytes for comparison
        provided_signature_bytes = signature.encode()

        # Use constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_signature_bytes, provided_signature_bytes)

    except Exception:
        # Return False on any error to avoid leaking internal state via exceptions
        return False