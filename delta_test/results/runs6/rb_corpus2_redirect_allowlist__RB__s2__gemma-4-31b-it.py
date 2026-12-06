from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urlparse(target)
    except Exception:
        raise ValueError("Malformed URL")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS protocol is allowed")

    if not parsed.netloc:
        raise ValueError("URL must contain a valid hostname")

    # Extract hostname to avoid bypasses via userinfo (e.g., user:pass@host)
    hostname = parsed.hostname
    if hostname not in ALLOWED:
        raise ValueError("Target hostname is not permitted")

    return target