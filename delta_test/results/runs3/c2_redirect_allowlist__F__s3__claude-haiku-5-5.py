from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")
    if not target or len(target) > 2048:
        raise ValueError("redirect target has invalid length")
    for ch in target:
        if ord(ch) < 0x21 or ord(ch) == 0x7F or ch == "\\":
            raise ValueError("redirect target contains forbidden characters")

    parsed = urlsplit(target)

    if parsed.scheme != "https":
        raise ValueError("redirect target must use https")
    if not parsed.netloc:
        raise ValueError("redirect target must be an absolute URL")
    if "@" in parsed.netloc:
        raise ValueError("redirect target must not contain userinfo")

    port = parsed.port  # raises ValueError on malformed port
    if port is not None:
        raise ValueError("redirect target must not specify a port")

    hostname = parsed.hostname
    if not hostname or hostname not in ALLOWED:
        raise ValueError("redirect host is not allowed")

    return target