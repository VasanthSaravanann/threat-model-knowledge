import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB limit to prevent DoS
TIME_WINDOW = 300  # 5 minutes tolerance for replay attacks

def verify(body, timestamp, signature, now):
    # DoS: Prevent unbounded body hashing
    if len(body) > MAX_BODY_SIZE:
        return False

    # Replay: Compare timestamp to now to ensure request is recent
    if abs(now - timestamp) > TIME_WINDOW:
        return False

    # Tampering/Replay: Construct payload as body + "." + timestamp
    # This ensures both the body and the timestamp are bound to the MAC
    payload = body + b"." + str(timestamp).encode()
    
    # Calculate HMAC-SHA256
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Information Disclosure: Use compare_digest to prevent timing attacks
    # and return a boolean rather than the expected MAC.
    return hmac.compare_digest(expected_mac, signature)