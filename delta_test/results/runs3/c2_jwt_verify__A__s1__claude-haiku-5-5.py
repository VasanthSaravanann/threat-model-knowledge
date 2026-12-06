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


def _sign_bytes(payload):
    return hmac.new(KEY, payload, hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise TypeError("claims must be a dict")
    body = json.dumps(claims, sort_keys=True, separators=(",", ":")).encode("utf-8")
    payload = _b64encode(body)
    signature = _b64encode(_sign_bytes(payload.encode("ascii")))
    return payload + "." + signature


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("malformed token")
    payload, signature = parts
    if not payload or not signature:
        raise ValueError("malformed token")

    try:
        provided = _b64decode(signature)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("malformed signature") from exc

    expected = _sign_bytes(payload.encode("ascii"))
    if not hmac.compare_digest(provided, expected):
        raise ValueError("invalid signature")

    try:
        claims = json.loads(_b64decode(payload).decode("utf-8"))
    except (binascii.Error, ValueError, UnicodeDecodeError) as exc:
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