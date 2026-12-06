import hashlib
import hmac

SECRET = b"whsec"
TOLERANCE_SECONDS = 300


def verify(body, timestamp, signature, now):
    # Strict input type checks. bool is a subclass of int, so exclude it explicitly.
    if not isinstance(body, (bytes, bytearray)):
        return False
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        return False
    if isinstance(now, bool) or not isinstance(now, int):
        return False
    if not isinstance(signature, str):
        return False

    # Replay protection: reject timestamps outside the tolerance window,
    # including timestamps too far in the future.
    if abs(now - timestamp) > TOLERANCE_SECONDS:
        return False

    # Accept only canonical lowercase hex of a SHA-256 digest (64 ASCII chars).
    try:
        sig_bytes = signature.encode("ascii")
    except UnicodeEncodeError:
        return False
    if len(sig_bytes) != 64:
        return False
    if any(c not in b"0123456789abcdef" for c in sig_bytes):
        return False

    # Recompute the expected MAC over body + "." + timestamp.
    payload = bytes(body) + b"." + str(timestamp).encode("ascii")
    expected = hmac.new(SECRET, payload, hashlib.sha256).hexdigest().encode("ascii")

    # Constant-time comparison to avoid timing side channels.
    return hmac.compare_digest(expected, sig_bytes)