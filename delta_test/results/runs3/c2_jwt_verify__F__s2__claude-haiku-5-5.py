import base64
import binascii
import hashlib
import hmac
import json
import math
import time

KEY = b"delta-key"
_SEP = "."


def _b64e(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64d(text: str) -> bytes:
    if not text or any(c not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_" for c in text):
        raise ValueError("invalid encoding")
    padding = "=" * (-len(text) % 4)
    try:
        return base64.urlsafe_b64decode(text + padding)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("invalid encoding") from exc


def _mac(payload: bytes) -> bytes:
    return hmac.new(KEY, payload, hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        body = json.dumps(claims, sort_keys=True, separators=(",", ":"),
                          allow_nan=False, ensure_ascii=True)
        if json.loads(body) != claims:
            raise ValueError("claims do not round-trip through JSON")
    except (TypeError, ValueError, OverflowError, RecursionError) as exc:
        raise ValueError("claims are not JSON-serializable") from exc

    payload = body.encode("ascii")
    encoded = _b64e(payload)
    signature = _b64e(_mac(encoded.encode("ascii")))
    return encoded + _SEP + signature


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    if len(token) > 8192:
        raise ValueError("token too large")
    try:
        token.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("token must be ASCII") from exc

    parts = token.split(_SEP)
    if len(parts) != 2:
        raise ValueError("malformed token")
    payload_b64, sig_b64 = parts

    provided = _b64d(sig_b64)
    expected = _mac(payload_b64.encode("ascii"))
    if len(provided) != len(expected) or not hmac.compare_digest(provided, expected):
        raise ValueError("signature verification failed")

    payload = _b64d(payload_b64)
    try:
        claims = json.loads(payload.decode("utf-8"),
                            parse_constant=_reject_constant)
    except (UnicodeDecodeError, ValueError, RecursionError) as exc:
        raise ValueError("malformed claims") from exc

    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("invalid exp claim")
        if isinstance(exp, float) and not math.isfinite(exp):
            raise ValueError("invalid exp claim")
        if exp <= time.time():
            raise ValueError("token expired")

    return claims


def _reject_constant(name):
    raise ValueError("non-finite number not allowed: " + name)