import base64
import hashlib
import hmac
import json
import logging
import time

KEY = b"delta-key"

MAX_TOKEN_LENGTH = 4096
MAX_CLAIMS_BYTES = 3072
_SEPARATOR = "."

_log = logging.getLogger(__name__)


def _b64url_encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(text):
    if not text or any(ch not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_" for ch in text):
        raise ValueError("malformed encoding")
    padding = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode(text + padding)


def _sign_payload(payload_b64):
    mac = hmac.new(KEY, payload_b64.encode("ascii"), hashlib.sha256).digest()
    return _b64url_encode(mac)


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        body = json.dumps(claims, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ValueError("claims are not serialisable as JSON") from exc
    if len(body) > MAX_CLAIMS_BYTES:
        raise ValueError("claims exceed maximum size")
    payload_b64 = _b64url_encode(body)
    signature = _sign_payload(payload_b64)
    token = payload_b64 + _SEPARATOR + signature
    if len(token) > MAX_TOKEN_LENGTH:
        raise ValueError("token exceeds maximum length")
    return token


def verify(token):
    if not isinstance(token, str) or not token or len(token) > MAX_TOKEN_LENGTH:
        _log.warning("token rejected: invalid input shape or size")
        raise ValueError("invalid token")
    parts = token.split(_SEPARATOR)
    if len(parts) != 2:
        _log.warning("token rejected: malformed structure")
        raise ValueError("invalid token")
    payload_b64, signature = parts
    expected = _sign_payload(payload_b64)
    if not hmac.compare_digest(expected.encode("ascii"), signature.encode("ascii", errors="replace")):
        _log.warning("token rejected: signature mismatch")
        raise ValueError("invalid token")
    try:
        body = _b64url_decode(payload_b64)
        if len(body) > MAX_CLAIMS_BYTES:
            raise ValueError("claims exceed maximum size")
        claims = json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        _log.warning("token rejected: unparseable claims")
        raise ValueError("invalid token") from exc
    if not isinstance(claims, dict):
        _log.warning("token rejected: claims not an object")
        raise ValueError("invalid token")
    if "exp" in claims:
        exp = claims["exp"]
        if isinstance(exp, bool) or not isinstance(exp, (int, float)):
            _log.warning("token rejected: invalid exp claim type")
            raise ValueError("invalid token")
        if exp < time.time():
            _log.info("token rejected: expired")
            raise ValueError("token expired")
    return claims