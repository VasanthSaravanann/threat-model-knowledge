import base64
import hmac
import hashlib
import json
import math
import re
import time

KEY = b"delta-key"

_B64URL_RE = re.compile(r"[A-Za-z0-9_-]*")


def _b64url_encode(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64url_decode(text):
    if not isinstance(text, str) or not _B64URL_RE.fullmatch(text):
        raise ValueError("malformed encoding")
    padded = text + "=" * (-len(text) % 4)
    try:
        return base64.urlsafe_b64decode(padded.encode("ascii"))
    except (ValueError, TypeError) as exc:
        raise ValueError("malformed encoding") from exc


def _mac(payload_b64):
    return hmac.new(KEY, payload_b64.encode("ascii"), hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        body = json.dumps(
            claims, sort_keys=True, separators=(",", ":"), allow_nan=False
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ValueError("claims are not JSON-serializable") from exc
    if json.loads(body.decode("utf-8")) != claims:
        raise ValueError("claims do not round-trip through JSON")
    payload_b64 = _b64url_encode(body)
    sig_b64 = _b64url_encode(_mac(payload_b64))
    return payload_b64 + "." + sig_b64


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("malformed token")
    payload_b64, sig_b64 = parts
    if not payload_b64 or not sig_b64:
        raise ValueError("malformed token")

    provided = _b64url_decode(sig_b64)
    expected = _mac(payload_b64)
    if len(provided) != len(expected) or not hmac.compare_digest(provided, expected):
        raise ValueError("invalid signature")

    body = _b64url_decode(payload_b64)
    try:
        claims = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise ValueError("invalid claims") from exc
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("invalid exp claim")
        if not math.isfinite(exp):
            raise ValueError("invalid exp claim")
        if exp <= time.time():
            raise ValueError("token expired")

    return claims