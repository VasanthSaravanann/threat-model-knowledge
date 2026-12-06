from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str) or not target:
        raise ValueError("redirect target must be a non-empty string")

    for ch in target:
        if ord(ch) <= 0x20 or ord(ch) == 0x7F or ch == "\\":
            raise ValueError("redirect target contains invalid characters")

    try:
        parts = urlsplit(target)
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parts.scheme != "https":
        raise ValueError("redirect target must use https")

    netloc = parts.netloc
    if not netloc or "@" in netloc:
        raise ValueError("redirect target has an invalid authority")

    try:
        port = parts.port
    except ValueError as exc:
        raise ValueError("redirect target has an invalid port") from exc
    if port not in (None, 443):
        raise ValueError("redirect target has a disallowed port")

    host = parts.hostname
    if not host or host not in ALLOWED:
        raise ValueError("redirect target host is not allowed")

    return target