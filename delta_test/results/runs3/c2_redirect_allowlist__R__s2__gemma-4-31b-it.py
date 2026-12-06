from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urlparse(target)
    except ValueError:
        raise ValueError("Invalid URL")

    if parsed.scheme != "https":
        raise ValueError("Scheme must be https")

    if not parsed.netloc:
        raise ValueError("URL must have a host")

    if parsed.username or parsed.password:
        raise ValueError("User information in authority is not allowed")

    # Extract hostname to avoid port numbers or brackets in netloc
    hostname = parsed.hostname
    if hostname not in ALLOWED:
        raise ValueError("Host not in allow-list")

    return target