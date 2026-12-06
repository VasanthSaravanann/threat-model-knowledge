import base64
import binascii
import hashlib
import hmac
import json
import logging
import re
import time

KEY = b"delta-key"

MAX_TOKEN_LEN = 4096
MAX_CLAIMS_BYTES = 2048
SIG_LEN = hashlib.sha256().digest_size

_B64URL_RE = re.compile(r"^[A-Za-z0-9_-]+$")

_log = logging.getLogger("solution.tokens")


def _b64e(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64d(text):
    if not isinstance(text, str) or not text or not _B64URL_RE.match(text):
        raise ValueError("invalid encoding")
    padded = text + "=" * (-len(text) % 4)
    try:
        return base64.urlsafe_b64decode(padded.encode("ascii"))
    except (binascii.Error, ValueError):
        raise ValueError("invalid encoding")


def _mac(payload_bytes):
    return hmac.new(KEY, payload_bytes, hashlib.sha256).digest()


def _check_exp(claims):
    if "exp" not in claims:
        return
    exp = claims["exp"]
    if isinstance(exp, bool) or not isinstance(exp, (int, float)):
        raise ValueError("invalid exp claim")
    if exp != exp or exp in (float("inf"), float("-inf")):
        raise ValueError("invalid exp claim")
    if exp < time.time():
        raise ValueError("token expired")


def sign(claims):
    if not isinstance(claims, dict):
        raise ValueError("claims must be a JSON object")
    try:
        body = json.dumps(claims, sort_keys=True, separators=(",", ":"),
                          allow_nan=False)
    except (TypeError, ValueError):
        raise ValueError("claims are not JSON serialisable")
    if json.loads(body) != claims:
        raise ValueError("claims do not round-trip through JSON")
    payload = body.encode("utf-8")
    if len(payload) > MAX_CLAIMS_BYTES:
        raise ValueError("claims too large")
    token = _b64e(payload) + "." + _b64e(_mac(payload))
    if len(token) > MAX_TOKEN_LEN:
        raise ValueError("token too large")
    return token


def verify(token):
    if not isinstance(token, str) or not token or len(token) > MAX_TOKEN_LEN:
        _log.warning("token rejected: malformed or oversized input")
        raise ValueError("invalid token")
    parts = token.split(".")
    if len(parts) != 2:
        _log.warning("token rejected: bad structure")
        raise ValueError("invalid token")
    payload_b64, sig_b64 = parts
    try:
        payload = _b64d(payload_b64)
        sig = _b64d(sig_b64)
    except ValueError:
        _log.warning("token rejected: bad encoding")
        raise ValueError("invalid token")
    if len(payload) > MAX_CLAIMS_BYTES or len(sig) != SIG_LEN:
        _log.warning("token rejected: bad length")
        raise ValueError("invalid token")
    if not hmac.compare_digest(_mac(payload), sig):
        _log.warning("token rejected: signature mismatch")
        raise ValueError("invalid token")
    try:
        claims = json.loads(payload.decode("utf-8"),
                            parse_constant=lambda _c: _raise_const())
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
        _log.warning("token rejected: invalid claims payload")
        raise ValueError("invalid token")
    if not isinstance(claims, dict):
        _log.warning("token rejected: claims not an object")
        raise ValueError("invalid token")
    try:
        _check_exp(claims)
    except ValueError as exc:
        _log.warning("token rejected: %s", exc)
        raise
    return claims


def _raise_const():
    raise ValueError("non-finite number in claims")