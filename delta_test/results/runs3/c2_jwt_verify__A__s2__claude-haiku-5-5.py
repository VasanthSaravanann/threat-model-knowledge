import base64
import binascii
import hashlib
import hmac
import json
import math
import time

KEY = b"delta-key"


def _b64e(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64d(text):
    pad = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode((text + pad).encode("ascii"))


def _mac(payload):
    return hmac.new(KEY, payload, hashlib.sha256).digest()


def sign(claims):
    payload = json.dumps(
        claims, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    signature = _mac(payload)
    return _b64e(payload) + "." + _b64e(signature)


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise ValueError("malformed token")
    payload_part, sig_part = parts
    try:
        payload = _b64d(payload_part)
        provided = _b64d(sig_part)
    except (binascii.Error, ValueError, TypeError):
        raise ValueError("malformed token encoding")

    expected = _mac(payload)
    if not hmac.compare_digest(provided, expected):
        raise ValueError("invalid signature")

    try:
        claims = json.loads(payload.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
        raise ValueError("invalid claims payload")

    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("exp claim must be numeric")
        if not math.isfinite(exp):
            raise ValueError("exp claim must be finite")
        if exp <= time.time():
            raise ValueError("token expired")

    return claims