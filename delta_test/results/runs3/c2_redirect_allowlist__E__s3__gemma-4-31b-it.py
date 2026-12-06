from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    if not target or len(target) > 2048:
        raise ValueError("Invalid target URL")

    try:
        parsed = urlparse(target)
    except Exception:
        raise ValueError("Malformed URL")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("Missing hostname")

    # Normalize hostname to prevent case-sensitivity bypasses
    hostname_lower = hostname.lower()

    if hostname_lower not in ALLOWED:
        raise ValueError("Target domain not allowed")

    return target