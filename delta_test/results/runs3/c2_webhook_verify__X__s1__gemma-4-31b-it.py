import hmac
import hashlib

SECRET = b"whsec"
MAX_BODY_SIZE = 10 * 1024 * 1024  # 10MB to prevent DoS
TIME_WINDOW = 300  # 5 minutes to prevent Replay

def verify(body, timestamp, signature, now):
    # Denial of service: prevent unbounded body hashing
    if len(body) > MAX_BODY_SIZE:
        return False

    # Replay: verify timestamp is within a reasonable window of now
    if abs(now - timestamp) > TIME_WINDOW:
        return False

    # Tampering/Replay: include both body and timestamp in the MAC
    # Construct payload as body + "." + timestamp
    payload = body + b"." + str(timestamp).encode()
    
    expected_mac = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    # Information disclosure: use constant_time_compare to prevent timing attacks
    # and do not return the expected MAC in the response
    return hmac.compare_digest(expected_mac, signature)