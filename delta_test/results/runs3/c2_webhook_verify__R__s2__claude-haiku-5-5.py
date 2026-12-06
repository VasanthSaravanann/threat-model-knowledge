import hashlib
import hmac

SECRET = b"whsec"
TOLERANCE_SECONDS = 300


def verify(body, timestamp, signature, now):
    if not isinstance(body, (bytes, bytearray)):
        raise TypeError("body must be bytes")
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        raise TypeError("timestamp must be an int")
    if isinstance(now, bool) or not isinstance(now, int):
        raise TypeError("now must be an int")
    if not isinstance(signature, str):
        raise TypeError("signature must be a str")

    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    payload = bytes(body) + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, payload, hashlib.sha256).hexdigest()

    try:
        provided = signature.encode("ascii")
    except UnicodeEncodeError:
        return False

    return hmac.compare_digest(expected.encode("ascii"), provided)