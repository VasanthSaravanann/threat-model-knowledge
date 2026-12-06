from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")

    if not target or target != target.strip():
        raise ValueError("redirect target is empty or has surrounding whitespace")

    for ch in target:
        if ord(ch) < 0x20 or ord(ch) == 0x7F or ch.isspace() or ch == "\\":
            raise ValueError("redirect target contains forbidden characters")

    try:
        parts = urlsplit(target)
        port = parts.port
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parts.scheme != "https":
        raise ValueError("redirect target must use https")

    if not parts.netloc or "@" in parts.netloc:
        raise ValueError("redirect target has invalid authority")

    host = parts.hostname
    if not host or host not in ALLOWED:
        raise ValueError("redirect host is not allowed")

    if port not in (None, 443):
        raise ValueError("redirect target uses a disallowed port")

    if parts.fragment and any(ord(c) > 0x7E for c in parts.fragment):
        raise ValueError("redirect target contains non-ASCII fragment")

    return target