"""Validate post-login redirect targets against an allowlist of HTTPS hosts."""

from urllib.parse import urlsplit

ALLOWED = ["app.example.com", "docs.example.com"]

# Archive-extraction threats from the design review (path traversal, size
# bombs, comment tampering, hash repudiation, eager parsing) do not apply to
# redirect validation, so they are not handled here.


def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("redirect target must be a string")
    if not target or target != target.strip():
        raise ValueError("redirect target is empty or has surrounding whitespace")
    if any(ord(ch) < 0x21 or ord(ch) == 0x7F for ch in target):
        raise ValueError("redirect target contains control or whitespace characters")
    if "\\" in target:
        raise ValueError("redirect target contains a backslash")

    try:
        parts = urlsplit(target)
        port = parts.port
    except ValueError as exc:
        raise ValueError("redirect target is not a well-formed URL") from exc

    if parts.scheme != "https":
        raise ValueError("redirect target must use https")
    if not parts.netloc or "@" in parts.netloc:
        raise ValueError("redirect target must not contain userinfo or be missing a host")

    host = parts.hostname
    if not host or host.lower() not in ALLOWED:
        raise ValueError("redirect target host is not allowed")
    if port not in (None, 443):
        raise ValueError("redirect target uses a non-default port")
    if parts.fragment and not parts.path:
        raise ValueError("redirect target is malformed")

    return target