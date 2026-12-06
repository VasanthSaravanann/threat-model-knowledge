import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies a signed webhook request.
    Addresses threat model by ensuring strict cryptographic verification
    and preventing replay attacks via timestamp validation.
    """
    # Prevent Replay Attacks: Validate timestamp is within a reasonable window (e.g., 5 mins)
    # This addresses the 'Repudiation' and 'Tampering' threats by ensuring the request is fresh.
    if abs(now - timestamp) > 300:
        return False

    # Construct the payload for HMAC verification
    # Payload: body + "." + timestamp + "." + nonce
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    # Calculate expected HMAC-SHA256
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    # Use compare_digest to prevent timing attacks (Information Disclosure)
    return hmac.compare_digest(expected_signature, signature)