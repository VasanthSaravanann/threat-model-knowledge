import base64
import hashlib
import hmac
import json
import logging
import time

KEY = b"delta-key"
MAX_TOKEN_LENGTH = 4096

_audit_log = logging.getLogger("solution.audit")


def _b64encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64decode(text):
    padding = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode((text + padding).encode("ascii"))


def _mac(payload_b64):
    return hmac.new(KEY, payload_b64.encode("ascii"), hashlib