import base64
import binascii
import hashlib
import hmac
import json
import logging
import time

KEY = b"delta-key"

MAX_PAYLOAD_BYTES = 4096
MAX_TOKEN_LENGTH = 8192

_log = logging.getLogger("solution.tokens")


def _fingerprint(token):
    # Log a stable, non-reversible identifier instead of raw token content.
    if isinstance(token, str):
        data = token.encode("utf-8", "backslashreplace")
    else:
        data = repr(type(token)).encode("ascii")
    return hashlib.sha256(data).hexdigest()[:16]


def _log_outcome(token, ok, reason):
    # Reason strings are fixed literals; the identifier is a hex fingerprint,
    # so no unescaped user input reaches the log line.
    _log.info(
        "token_verify id=%s outcome=%s reason=%s",
        _fingerprint(token),
        "accept" if ok else "reject",
        reason,
    )


def _b64encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _