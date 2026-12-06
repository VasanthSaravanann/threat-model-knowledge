from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urlparse(target)
    except Exception:
        raise ValueError("Invalid URL format")

    if parsed.scheme != "https":
        raise ValueError("Only https scheme is allowed")

    if not parsed.netloc:
        raise ValueError("URL must contain a host")

    if parsed.username or parsed.password:
        raise ValueError("User information in authority is not allowed")

    # The netloc can contain port (e.g., app.example.com:443)
    # We split by colon to extract the hostname
    host = parsed.hostname
    if not host or host not in ALLOWED:
        raise ValueError("Host is not in the allow-list")

    return target