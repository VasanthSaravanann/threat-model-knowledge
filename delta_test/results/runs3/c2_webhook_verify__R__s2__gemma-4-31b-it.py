import hmac
import hashlib

SECRET = b"whsec"
WINDOW = 300  # 5 minutes

def verify(body, timestamp, signature, now):
    """
    Verifies an inbound webhook signature.
    """
    # Verify timestamp window to prevent replay attacks
    if abs(now - timestamp) > WINDOW:
        return False

    # Construct the signed payload: body + "." + timestamp
    payload = body + b"." + str(timestamp).encode()

    # Calculate HMAC-SHA256
    expected_signature = hmac.new(
        SECRET,
        payload,
        hashlib.sha256
    ).hexdigest()

    # Use compare_digest to prevent timing attacks
    return hmac.compare_digest(expected_signature, signature)