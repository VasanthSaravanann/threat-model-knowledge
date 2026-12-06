import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB to prevent DoS
TIME_TOLERANCE = 300  # 5 minutes to prevent Replay

def verify(body, timestamp, signature, now):
    if len(body) > MAX_BODY_SIZE:
        return False

    if abs(now - timestamp) > TIME_TOLERANCE:
        return False

    payload = body + b"." + str(timestamp).encode()
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    return hmac.compare_digest(expected_mac, signature)