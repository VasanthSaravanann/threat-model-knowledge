from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str) or not target:
        raise ValueError("redirect target must be a non-empty string")

    if any(ord(c) <= 0x20 or ord(c) == 0x7F for c in target) or "\\" in target:
        raise ValueError("redirect target contains forbidden characters")

    try:
        parsed = urlsplit(target)
        port = parsed.port
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parsed.scheme != "https":
        raise ValueError("redirect target must use https")

    netloc = parsed.netloc
    if not netloc or "@" in netloc:
        raise ValueError("redirect target must have a host and no userinfo")

    if port is not None and port != 443:
        raise ValueError("redirect target uses a disallowed port")

    hostname = parsed.hostname
    if not hostname or hostname not in ALLOWED:
        raise ValueError("redirect host is not allowed")

    return target