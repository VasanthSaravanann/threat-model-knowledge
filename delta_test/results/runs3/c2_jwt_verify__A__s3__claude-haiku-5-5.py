import base64
import binascii
import hashlib
import hmac
import json
import time

KEY = b"delta-key"


def _b64encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64decode(text):
    padding = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode((text + padding).encode("ascii"))


def _mac(payload_segment):
    return hmac.new(KEY, payload_segment.encode("ascii"), hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise TypeError("claims must be a dict")
    body = json.dumps(
        claims, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    payload_segment = _b64encode(body)
    signature_segment = _b64encode(_mac(payload_segment))
    return payload_segment + "." + signature_segment


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("malformed token")
    payload_segment, signature_segment = parts
    if not payload_segment or not signature_segment:
        raise ValueError("malformed token")

    try:
        supplied = _b64decode(signature_segment)
    except (binascii.Error, UnicodeEncodeError, ValueError) as exc:
        raise ValueError("malformed signature") from exc

    expected = _mac(payload_segment)
    if not hmac.compare_digest(supplied, expected):
        raise ValueError("invalid signature")

    try:
        body = _b64decode(payload_segment)
        claims = json.loads(body.decode("utf-8"))
    except (binascii.Error, UnicodeError, ValueError, TypeError) as exc:
        raise ValueError("malformed claims") from exc

    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("invalid exp claim")
        if exp <= time.time():
            raise ValueError("token expired")

    return claims