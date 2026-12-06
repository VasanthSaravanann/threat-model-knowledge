from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")

    if not target or any(ord(ch) < 0x21 or ord(ch) == 0x7F for ch in target):
        raise ValueError("redirect target contains whitespace or control characters")

    if "\\" in target:
        raise ValueError("redirect target contains a backslash")

    parts = urlsplit(target)

    if parts.scheme.lower() != "https":
        raise ValueError("redirect target scheme must be https")

    netloc = parts.netloc
    if not netloc or "@" in netloc:
        raise ValueError("redirect target must not contain user information")

    if parts.username is not None or parts.password is not None:
        raise ValueError("redirect target must not contain user information")

    host = parts.hostname
    if not host:
        raise ValueError("redirect target has no host")

    # Accessing .port raises ValueError for malformed or out-of-range ports.
    parts.port

    if host.lower() not in ALLOWED:
        raise ValueError("redirect target host is not allowed")

    return target