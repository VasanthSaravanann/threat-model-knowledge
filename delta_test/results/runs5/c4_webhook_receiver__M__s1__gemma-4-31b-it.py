import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies the authenticity of a signed webhook request.
    Prevents replay attacks by checking the timestamp against 'now'.
    Prevents timing attacks using hmac.compare_digest.
    """
    # Prevent replay attacks: ensure the request is recent (e.g., within 5 minutes)
    # This addresses potential Denial of Service/Repudiation by limiting window of validity
    if abs(now - timestamp) > 300:
        return False

    # Construct the payload for signing
    # Format: body + "." + timestamp + "." + nonce
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    # Compute HMAC-SHA256
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    # Constant-time comparison to prevent timing attacks (Information Disclosure)
    return hmac.compare_digest(expected_signature, signature)