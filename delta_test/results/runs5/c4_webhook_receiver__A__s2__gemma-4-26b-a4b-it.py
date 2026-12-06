import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, nonce, signature, now):
    if abs(now - timestamp) > 300:
        return False
    
    payload = body + b"." + str(timestamp).encode() + b"." + nonce.encode()
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    
    return hmac.compare_digest(expected_signature, signature)