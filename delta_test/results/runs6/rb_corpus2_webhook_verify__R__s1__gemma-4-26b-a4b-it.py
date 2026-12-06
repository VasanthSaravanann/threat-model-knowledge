import hmac
import hashlib

SECRET = b"whsec"
MAX_AGE_SECONDS = 300

def verify(body, timestamp, signature, now):
    if abs(now - timestamp) > MAX_AGE_SECONDS:
        return False

    message = body + b"." + str(timestamp).encode()
    expected_signature = hmac.new(
        SECRET,
        msg=message,
        digestmod=hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(expected_signature, signature)