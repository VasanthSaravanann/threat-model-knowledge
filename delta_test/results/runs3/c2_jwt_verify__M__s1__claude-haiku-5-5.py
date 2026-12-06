import base64
import hashlib
import hmac
import json
import time

KEY = b"delta-key"
MAX_TOKEN_LENGTH = 8192


def _b64encode(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=")


def _b64decode(data):
    padding = b"=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)


def _mac(payload_b64):
    return _b64encode(hmac.new(KEY, payload_b64, hashlib.sha256).digest())


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        body = json.dumps(
            claims,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ValueError("claims are not JSON-serializable") from None
    if json.loads(body.decode("utf-8")) != claims:
        raise ValueError("claims do not round-trip through JSON")
    payload_b64 = _b64encode(body)
    return payload_b64.decode("ascii") + "." + _mac(payload_b64).decode("ascii")


def verify(token):
    if not isinstance(token, str):
        raise ValueError("invalid token")
    if len(token) > MAX_TOKEN_LENGTH:
        raise ValueError("invalid token")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("invalid token")
    payload_part, sig_part = parts
    if not payload_part or not sig_part:
        raise ValueError("invalid token")
    try:
        payload_b64 = payload_part.encode("ascii")
        sig_b64 = sig_part.encode("ascii")
    except UnicodeEncodeError:
        raise ValueError("invalid token") from None

    expected = _mac(payload_b64)
    if not hmac.compare_digest(expected, sig_b64):
        raise ValueError("invalid token")

    try:
        body = _b64decode(payload_b64)
        claims = json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise ValueError("invalid token") from None

    if not isinstance(claims, dict):
        raise ValueError("invalid token")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("invalid token")
        if time.time() >= exp:
            raise ValueError("token expired")

    return claims