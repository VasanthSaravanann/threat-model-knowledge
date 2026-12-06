import string
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

_FORBIDDEN_CHARS = set(string.whitespace) | set(chr(c) for c in range(0x20)) | {chr(0x7F), "\\"}


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")
    if not target or any(ch in _FORBIDDEN_CHARS for ch in target):
        raise ValueError("redirect target contains forbidden characters")

    try:
        parts = urlsplit(target)
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parts.scheme != "https":
        raise ValueError("redirect target must use https")
    if not parts.netloc or parts.username is not None or parts.password is not None:
        raise ValueError("redirect target must not contain credentials or be empty-host")

    try:
        port = parts.port
    except ValueError as exc:
        raise ValueError("invalid port in redirect target") from exc
    if port not in (None, 443):
        raise ValueError("redirect target must use the default https port")

    hostname = parts.hostname
    if not hostname or hostname.lower() not in ALLOWED:
        raise ValueError("redirect host is not allowed")

    return target