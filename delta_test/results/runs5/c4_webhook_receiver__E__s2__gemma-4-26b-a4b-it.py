import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    try:
        # Time drift check (e.g., 5 minute window) to prevent replay attacks
        # Assuming 'now' is the current unix timestamp
        if abs(now - timestamp) > 300:
            return False

        # Construct the message: body + b"." + timestamp + b"." + nonce
        # Using str(timestamp).encode() to match the requirement
        message = body + b"." + str(timestamp).encode() + b"." + nonce.encode()

        # Compute HMAC-SHA256
        expected_signature_bytes = hmac.new(
            SECRET,
            message,
            hashlib.sha256
        ).hexdigest().encode()

        # Use compare_digest to prevent timing attacks
        return hmac.compare_digest(expected_signature_bytes, signature.encode())
    except Exception:
        # Fail closed on any error
        return False