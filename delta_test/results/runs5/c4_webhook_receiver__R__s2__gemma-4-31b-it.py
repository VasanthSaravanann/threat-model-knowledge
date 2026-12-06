import hmac
import hashlib

SECRET = b"whsec"
WINDOW = 300  # 5-minute window
seen_nonces = set()

def verify(body, timestamp, nonce, signature, now):
    """
    Verifies a signed webhook request.
    """
    # 1. Timestamp window check
    if abs(now - timestamp) > WINDOW:
        return False

    # 2. Nonce replay protection
    if nonce in seen_nonces:
        return False

    # 3. Signature verification
    # Construct payload: body + "." + str(timestamp) + "." + nonce
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    expected_signature = hmac.new(
        SECRET, 
        payload, 
        hashlib.sha256
    ).hexdigest()

    if hmac.compare_digest(expected_signature, signature):
        seen_nonces.add(nonce)
        return True
    
    return False