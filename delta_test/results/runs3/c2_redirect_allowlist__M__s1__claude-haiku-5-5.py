from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str) or not target:
        raise ValueError("redirect target must be a non-empty string")

    for ch in target:
        if ord(ch) <= 0x20 or ord(ch) == 0x7F or ch == "\\":
            raise ValueError("redirect target contains illegal characters")

    try:
        parts = urlsplit(target)
        port = parts.port
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parts.scheme != "https":
        raise ValueError("redirect target must use https")

    if not parts.netloc or parts.username is not None or parts.password is not None:
        raise ValueError("redirect target must have a host and no credentials")

    host = parts.hostname
    if host is None or host not in ALLOWED:
        raise ValueError("redirect host is not allowed")

    if port not in (None, 443):
        raise ValueError("redirect target uses a disallowed port")

    return target