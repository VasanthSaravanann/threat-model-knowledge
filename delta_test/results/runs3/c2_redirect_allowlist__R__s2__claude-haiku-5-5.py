from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")
    if not target or any(ord(ch) < 0x21 or ord(ch) == 0x7F for ch in target):
        raise ValueError("redirect target contains whitespace or control characters")
    if "\\" in target:
        raise ValueError("redirect target contains a backslash")

    try:
        parts = urlsplit(target)
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parts.scheme.lower() != "https":
        raise ValueError("redirect target scheme must be https")

    netloc = parts.netloc
    if not netloc:
        raise ValueError("redirect target has no host")
    if "@" in netloc:
        raise ValueError("redirect target must not contain user information")

    try:
        port = parts.port
    except ValueError as exc:
        raise ValueError("redirect target has an invalid port") from exc
    if port not in (None, 443):
        raise ValueError("redirect target has a non-default port")

    host = parts.hostname
    if not host:
        raise ValueError("redirect target has no host")
    host = host.lower().rstrip(".")
    if host not in ALLOWED:
        raise ValueError("redirect target host is not allowed")

    return target