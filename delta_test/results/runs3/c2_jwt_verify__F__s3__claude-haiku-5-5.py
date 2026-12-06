import base64
import hashlib
import hmac
import json
import math
import re
import time

KEY = b"delta-key"

_B64URL_RE = re.compile(r"[A-Za-z0-9_-]*")


def _b64e(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64d(segment):
    if not isinstance(segment, str) or not _B64URL_RE.fullmatch(segment):
        raise ValueError("malformed base64url segment")
    if len(segment) % 4 == 1:
        raise ValueError("malformed base64url segment")
    padded = segment + "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(padded.encode("ascii"))


def _mac(message):
    return hmac.new(KEY, message, hashlib.sha256).digest()


def _reject_constant(name):
    raise ValueError("non-standard JSON constant: " + name)


def sign(claims):
    if not isinstance(claims, dict):
        raise TypeError("claims must be a JSON object (dict)")
    payload = json.dumps(
        claims,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
        ensure_ascii=False,
    ).encode("utf-8")
    payload_b64 = _b64e(payload)
    signature_b64 = _b64e(_mac(payload_b64.encode("ascii")))
    return payload_b64 + "." + signature_b64


def verify(token):
    if not isinstance(token, str):
        raise ValueError("token must be a string")
    parts = token.split(".")
    if len(parts) != 2:
        raise ValueError("malformed token")
    payload_b64, signature_b64 = parts
    if not payload_b64 or not signature_b64:
        raise ValueError("malformed token")

    try:
        provided_sig = _b64d(signature_b64)
    except (ValueError, TypeError):
        raise ValueError("malformed signature")

    expected_sig = _mac(payload_b64.encode("ascii"))
    if not hmac.compare_digest(provided_sig, expected_sig):
        raise ValueError("invalid signature")

    try:
        payload = _b64d(payload_b64)
        claims = json.loads(
            payload.decode("utf-8"),
            parse_constant=_reject_constant,
        )
    except (ValueError, TypeError, UnicodeDecodeError):
        raise ValueError("malformed claims")

    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")

    if "exp" in claims:
        exp = claims["exp"]