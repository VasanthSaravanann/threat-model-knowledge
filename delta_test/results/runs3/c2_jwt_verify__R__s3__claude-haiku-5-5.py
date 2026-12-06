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
    if not isinstance(text, str) or not text:
        raise ValueError("invalid encoding")
    padded = text + "=" * (-len(text) % 4)
    try:
        return base64.urlsafe_b64decode(padded.encode("ascii"))
    except (binascii.Error, UnicodeEncodeError) as exc:
        raise ValueError("invalid encoding") from exc


def _sign_bytes(payload_bytes):
    return hmac.new(KEY, payload_bytes, hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        payload_bytes = json.dumps(
            claims, sort_keys=True, separators=(",", ":"), allow_nan=False
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ValueError("claims are not JSON serializable") from exc
    signature = _sign_bytes(payload_bytes)
    return _b64encode(payload_bytes) + "." + _b64encode(signature)


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("token is malformed or unsigned")
    payload_part, signature_part = parts
    if not payload_part or not signature_part:
        raise ValueError("token is malformed or unsigned")

    payload_bytes = _b64decode(payload_part)
    provided_signature = _b64decode(signature_part)

    expected_signature = _sign_bytes(payload_bytes)
    if not hmac.compare_digest(provided_signature, expected_signature):
        raise ValueError("signature verification failed")

    try:
        claims = json.loads(payload_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("claims are not valid JSON") from exc

    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("exp claim must be numeric")
        if exp < time.time():
            raise ValueError("token has expired")

    return claims