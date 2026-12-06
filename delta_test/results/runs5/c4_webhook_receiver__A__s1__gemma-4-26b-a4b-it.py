import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    try:
        # Check if timestamp is within a reasonable window (e.g., 5 minutes)
        # to prevent replay attacks, though the prompt focuses on signature verification.
        # We assume 'now' is provided to validate the freshness.
        if abs(now - timestamp) > 300:
            return False

        # Construct the message: body + "." + timestamp + "." + nonce
        message = body + b"." + str(timestamp).encode() + b"." + nonce.encode()

        # Compute HMAC-SHA256
        expected_signature = hmac.new(
            SECRET,
            message,
            hashlib.sha256
        ).hexdigest()

        # Use constant-time comparison to prevent timing attacks
        return hmac.compare_digest(expected_signature, signature)
    except Exception:
        return False