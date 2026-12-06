from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urlparse(target)
    except Exception:
        raise ValueError("Invalid URL")

    if parsed.scheme != "https":
        raise ValueError("Scheme must be https")

    if not parsed.netloc:
        raise ValueError("Missing host")

    if parsed.username or parsed.password:
        raise ValueError("User information in authority is not allowed")

    # hostname is the lowercase host without port
    host = parsed.hostname
    if host not in ALLOWED:
        raise ValueError("Host not in allow-list")

    return target