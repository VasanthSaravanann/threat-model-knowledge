import base64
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
    except (ValueError, UnicodeEncodeError) as exc:
        raise ValueError("invalid encoding") from exc


def _sign_bytes(payload):
    return hmac.new(KEY, payload, hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    body = json.dumps(claims, sort_keys=True, separators=(",", ":")).encode("utf-8")
    payload_part = _b64encode(body)
    signature_part = _b64encode(_sign_bytes(payload_part.encode("ascii")))
    return payload_part + "." + signature_part


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("token has no signature or is malformed")
    payload_part, signature_part = parts
    if not payload_part or not signature_part:
        raise ValueError("token has no signature or is malformed")

    # Recompute and compare the signature before using any claims.
    provided = _b64decode(signature_part)
    expected = _sign_bytes(payload_part.encode("ascii"))
    if not hmac.compare_digest(provided, expected):
        raise ValueError("signature mismatch")

    body = _b64decode(payload_part)
    try:
        claims = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("invalid claims") from exc
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            raise ValueError("invalid exp claim")
        if exp < time.time():
            raise ValueError("token has expired")

    return claims