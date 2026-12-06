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
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    if isinstance(signature, str):
        try:
            sig_bytes = signature.encode("ascii")
        except UnicodeEncodeError:
            return False
    elif isinstance(signature, (bytes, bytearray)):
        sig_bytes = bytes(signature)
    else:
        return False

    message = bytes(body) + b"." + str(timestamp).encode()
    expected = hmac.new(SECRET, message, hashlib.sha256).hexdigest().encode("ascii")

    return hmac.compare_digest(expected, sig_bytes)