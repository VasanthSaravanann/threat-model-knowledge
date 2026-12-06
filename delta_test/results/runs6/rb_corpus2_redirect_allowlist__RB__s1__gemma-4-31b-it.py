from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urlparse(target)
    except Exception:
        raise ValueError("Malformed URL")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS protocol is allowed")

    if not parsed.hostname or parsed.hostname not in ALLOWED:
        raise ValueError("Target hostname is not allowed")

    return target