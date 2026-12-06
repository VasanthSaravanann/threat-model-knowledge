import base64
import hashlib
import hmac
import json
import logging
import re
import time

KEY = b"delta-key"

MAX_TOKEN_LEN = 8192
MAX_CLAIMS_BYTES = 4096

_B64URL_RE = re.compile(r"^[A-Za-z0-9_-]+$")
_log = logging.getLogger(__name__)


def _b64url_encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(text):
    if not _B64URL_RE.fullmatch(text):
        raise ValueError("malformed token encoding")
    padded = text + "=" * (-len(text) % 4)
    try:
        return base64.urlsafe_b64decode(padded.encode("ascii"))
    except (ValueError, UnicodeEncodeError) as exc:
        raise ValueError("malformed token encoding") from exc


def _compute_signature(payload_b64):
    return hmac.new(KEY, payload_b64.encode("ascii"), hashlib.sha256).digest()


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        payload = json.dumps(
            claims, sort_keys=True, separators=(",", ":"), allow_nan=False
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ValueError("claims are not serializable as JSON") from exc
    if len(payload) > MAX_CLAIMS_BYTES:
        raise ValueError("claims exceed maximum size")
    try:
        if json.loads(payload.decode("utf-8")) != claims:
            raise ValueError("claims do not round-trip through JSON")
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("claims do not round-trip through JSON") from exc

    payload_b64 = _b64url_encode(payload)
    signature_b64 = _b64url_encode(_compute_signature(payload_b64))
    token = payload_b64 + "." + signature_b64
    if len(token) > MAX_TOKEN_LEN:
        raise ValueError("token exceeds maximum size")
    return token


def verify(token):
    if not isinstance(token, str) or not token or len(token) > MAX_TOKEN_LEN:
        _log.warning("token rejected: invalid input shape or size")
        raise ValueError("invalid token")

    parts = token.split(".")
    if len(parts) != 2:
        _log.warning("token rejected: malformed structure")
        raise ValueError("invalid token")
    payload_b64, signature_b64 = parts

    try:
        provided_sig = _b64url_decode(signature_b64)
        payload = _b64url_decode(payload_b64)
    except ValueError:
        _log.warning("token rejected: malformed encoding")
        raise ValueError("invalid token")

    if len(payload) > MAX_CLAIMS_BYTES:
        _log.warning("token rejected: payload too large")
        raise ValueError("invalid token")