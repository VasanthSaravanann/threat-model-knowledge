import hmac
import hashlib

SECRET = b"whsec"
TOLERANCE_SECONDS = 300
MAX_SIGNATURE_LENGTH = 128  # hex SHA-256 digest is 64 characters


def verify(body, timestamp, signature, now):
    # Strict type checks; bool is a subclass of int, so exclude it explicitly.
    if not isinstance(body, (bytes, bytearray)):
        return False
    if not isinstance(timestamp, int) or isinstance(timestamp, bool):
        return False
    if not isinstance(now, int) or isinstance(now, bool):
        return False
    if not isinstance(signature, str):
        return False

    # Replay protection: reject timestamps outside the tolerance window,
    # including timestamps too far in the future.
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    # Bound and normalize the signature before comparing.
    if len(signature) > MAX_SIGNATURE_LENGTH:
        return False
    try:
        provided = signature.strip().lower().encode("ascii")
    except UnicodeEncodeError:
        return False

    signed_payload = bytes(body) + b"." + str(timestamp).encode("ascii")
    expected = hmac.new(SECRET, signed_payload, hashlib.sha256).hexdigest().encode("ascii")

    # Constant-time comparison to prevent timing attacks.
    return hmac.compare_digest(expected, provided)