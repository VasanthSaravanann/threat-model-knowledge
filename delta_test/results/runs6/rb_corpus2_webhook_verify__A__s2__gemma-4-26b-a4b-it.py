import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    # Check if the timestamp is within a reasonable window (e.g., 5 minutes)
    # This is a security best practice to prevent replay attacks.
    # However, the prompt asks strictly for the HMAC verification logic.
    if abs(now - timestamp) > 300:
        return False

    # Construct the message to sign: body + b"." + timestamp_as_bytes
    message = body + b"." + str(timestamp).encode()

    # Compute the HMAC-SHA256 signature
    expected_signature_bytes = hmac.new(
        SECRET,
        message,
        hashlib.sha256
    ).hexdigest().encode()

    # Use constant_time_compare to prevent timing attacks
    return hmac.compare_digest(expected_signature_bytes, signature.encode())