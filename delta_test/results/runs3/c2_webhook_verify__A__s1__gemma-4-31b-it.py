import hmac
import hashlib

SECRET = b"whsec"

def verify(body, timestamp, signature, now):
    payload = body + b"." + str(timestamp).encode()
    expected_signature = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected_signature, signature)