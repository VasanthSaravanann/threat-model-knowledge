from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

MAX_LENGTH = 2048
ALLOWED_PORTS = (None, 443)


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")
    if not target or len(target) > MAX_LENGTH:
        raise ValueError("redirect target has invalid length")
    if not target.isascii():
        raise ValueError("redirect target must be ASCII")
    if any(ord(c) < 0x21 or ord(c) == 0x7F for c in target):
        raise ValueError("redirect target contains whitespace or control characters")
    if "\\" in target:
        raise ValueError("backslashes are not allowed")

    try:
        parsed = urlsplit(target)
    except ValueError as exc:
        raise ValueError("malformed redirect target") from exc

    if parsed.scheme != "https":
        raise ValueError("redirect target must use https")

    netloc = parsed.netloc
    if not netloc or "@" in netloc:
        raise ValueError("redirect target must not contain credentials or an empty host")

    try:
        port = parsed.port
    except ValueError as exc:
        raise ValueError("invalid port") from exc
    if port not in ALLOWED_PORTS:
        raise ValueError("port not allowed")

    host = parsed.hostname
    if not host or host.endswith("."):
        raise ValueError("invalid host")
    if host not in ALLOWED:
        raise ValueError("host not allowed")

    return target