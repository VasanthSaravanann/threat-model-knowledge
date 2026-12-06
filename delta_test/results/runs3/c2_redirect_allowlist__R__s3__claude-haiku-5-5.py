from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str) or not target:
        raise ValueError("redirect target must be a non-empty string")

    if any(ord(ch) < 0x21 or ord(ch) == 0x7F or ch == "\\" for ch in target):
        raise ValueError("redirect target contains illegal characters")

    try:
        parts = urlsplit(target)
        port = parts.port
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parts.scheme != "https":
        raise ValueError("redirect target must use https")

    if not parts.netloc or parts.hostname is None:
        raise ValueError("redirect target must have a host")

    if "@" in parts.netloc or parts.username is not None or parts.password is not None:
        raise ValueError("redirect target must not contain user information")

    if port is not None and port != 443:
        raise ValueError("redirect target must use the default https port")

    if parts.hostname.lower() not in ALLOWED:
        raise ValueError("redirect target host is not allowed")

    return target