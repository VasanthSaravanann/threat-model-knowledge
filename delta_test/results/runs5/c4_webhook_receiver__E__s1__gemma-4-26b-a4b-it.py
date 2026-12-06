import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies the authenticity of a webhook.
    Returns True if the signature is valid and the timestamp is within a reasonable window.
    """
    # Fail closed: if any input is invalid type, return False
    if not isinstance(body, bytes):
        return False
    if not isinstance(timestamp, int) or not isinstance(now, int):
        return False
    if not isinstance(nonce, str) or not isinstance(signature, str):
        return False

    # Prevent replay attacks: check if timestamp is too old (e.g., 5 minute window)
    # This assumes 'now' is provided by the caller as the current Unix epoch
    if abs(now - timestamp) > 300:
        return False

    try:
        # Construct the message to sign: body + "." + timestamp + "." + nonce
        # Using bytes for all concatenation to avoid encoding issues
        message = body + b"." + str(timestamp).encode() + b"." + nonce.encode()

        # Compute HMAC-SHA256
        expected_hmac = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

        # Use constant_time_compare to prevent timing attacks
        return hmac.compare_digest(expected_hmac, signature)
    except Exception:
        # Fail closed on any unexpected error during computation
        return False