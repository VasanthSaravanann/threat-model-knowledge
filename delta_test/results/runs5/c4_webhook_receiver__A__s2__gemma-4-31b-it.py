import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    # Prevent replay attacks by checking timestamp drift (e.g., 5 minutes)
    if abs(now - timestamp) > 300:
        return False

    # Construct the payload to sign
    # body + b"." + str(timestamp) + b"." + nonce.encode()
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    
    # Calculate the HMAC-SHA256 signature
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    # Use hmac.compare_digest to prevent timing attacks
    return hmac.compare_digest(expected_signature, signature)