import string
from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

_ALLOWED_HOSTS = frozenset(h.lower() for h in ALLOWED)
_FORBIDDEN_CHARS = set(string.whitespace) | set(chr(c) for c in range(0x20)) | {chr(0x7F), "\\"}


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")
    if not target or target != target.strip():
        raise ValueError("redirect target is empty or has surrounding whitespace")
    if not target.isascii():
        raise ValueError("redirect target must be ASCII")
    if any(ch in _FORBIDDEN_CHARS for ch in target):
        raise ValueError("redirect target contains forbidden characters")
    if len(target) > 2048:
        raise ValueError("redirect target too long")

    try:
        parts = urlsplit(target)
    except ValueError as exc:
        raise ValueError("redirect target is malformed") from exc

    if parts.scheme.lower() != "https":
        raise ValueError("redirect target must use https")
    if not parts.netloc:
        raise ValueError("redirect target must be absolute")
    if "@" in parts.netloc:
        raise ValueError("redirect target must not contain credentials")
    if ":" in parts.netloc:
        raise ValueError("redirect target must not specify a port")

    try:
        port = parts.port
    except ValueError as exc:
        raise ValueError("redirect target has invalid port") from exc
    if port is not None:
        raise ValueError("redirect target must not specify a port")

    host = (parts.hostname or "").lower()
    if not host or host.endswith("."):
        raise ValueError("redirect target has invalid host")
    if host not in _ALLOWED_HOSTS:
        raise ValueError("redirect target host is not allowed")

    if parts.username is not None or parts.password is not None:
        raise ValueError("redirect target must not contain credentials")

    return target