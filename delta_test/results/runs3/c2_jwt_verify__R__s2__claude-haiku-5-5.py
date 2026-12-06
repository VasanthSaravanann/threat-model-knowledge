import base64
import hashlib
import hmac
import json
import time

KEY = b"delta-key"


def _b64encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64decode(text):
    if not text or any(ord(c) > 127 for c in text):
        raise ValueError("invalid encoding")
    padding = "=" * (-len(text) % 4)
    try:
        return base64.urlsafe_b64decode((text + padding).encode("ascii"))
    except (ValueError, TypeError) as exc:
        raise ValueError("invalid encoding") from exc


def _mac(payload_b64):
    return hmac.new(KEY, payload_b64.encode("ascii"), hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        body = json.dumps(claims, sort_keys=True, separators=(",", ":"))
        if json.loads(body) != claims:
            raise ValueError("claims do not round-trip through JSON")
    except (TypeError, ValueError) as exc:
        raise ValueError("claims are not JSON serializable") from exc
    payload_b64 = _b64encode(body.encode("utf-8"))
    signature_b64 = _b64encode(_mac(payload_b64))
    return payload_b64 + "." + signature_b64


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("token is malformed or unsigned")
    payload_b64, signature_b64 = parts
    if not payload_b64 or not signature_b64:
        raise ValueError("token is malformed or unsigned")

    provided = _b64decode(signature_b64)
    expected = _mac(payload_b64)
    if not hmac.compare_digest(provided, expected):
        raise ValueError("signature verification failed")

    try:
        claims = json.loads(_b64decode(payload_b64).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("claims are not valid JSON") from exc
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("exp claim must be a number")
        if exp < time.time():
            raise ValueError("token has expired")

    return claims