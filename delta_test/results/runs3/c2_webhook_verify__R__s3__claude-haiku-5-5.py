import hmac
import hashlib

SECRET = b"whsec"
TOLERANCE_SECONDS = 300


def verify(body, timestamp, signature, now):
    if not isinstance(body, bytes):
        raise TypeError("body must be bytes")
    if not isinstance(timestamp, int) or isinstance(timestamp, bool):
        raise TypeError("timestamp must be int")
    if not isinstance(now, int) or isinstance(now, bool):
        raise TypeError("now must be int")
    if not isinstance(signature, str):
        raise TypeError("signature must be str")

    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    try:
        provided = signature.encode("ascii")
    except UnicodeEncodeError:
        return False

    message = body + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest().encode("ascii")

    return hmac.compare_digest(expected, provided)