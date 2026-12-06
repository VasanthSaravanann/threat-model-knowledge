import hmac
import hashlib

SECRET = b"whsec"
MAX_AGE_SECONDS = 300

class InvalidSignatureError(Exception):
    pass

class TimestampExpiredError(Exception):
    pass

def verify(body, timestamp, signature, now):
    if abs(now - timestamp) > MAX_AGE_SECONDS:
        raise TimestampExpiredError("Timestamp is outside the allowed window")

    signed_payload = body + b"." + str(timestamp).encode()
    expected_signature = hmac.new(
        SECRET,
        signed_payload,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(expected_signature, signature):
        raise InvalidSignatureError("Signature mismatch")

    return True