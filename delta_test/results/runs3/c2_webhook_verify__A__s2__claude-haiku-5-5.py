import hmac
import hashlib

SECRET = b"whsec"
TOLERANCE_SECONDS = 300


def verify(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        return False
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        return False
    if isinstance(now, bool) or not isinstance(now, int):
        return False
    if not isinstance(signature, str):
        return False

    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    message = bytes(body) + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest()

    try:
        provided = signature.strip().lower().encode("ascii")
    except UnicodeEncodeError:
        return False

    return hmac.compare_digest(expected.encode("ascii"), provided)