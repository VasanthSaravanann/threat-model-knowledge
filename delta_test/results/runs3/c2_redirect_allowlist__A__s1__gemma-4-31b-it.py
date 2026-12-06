import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Invalid URL")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")
    
    if not parsed.netloc:
        raise ValueError("Missing domain")

    # Normalize hostname to prevent bypasses (e.g., trailing dots)
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("Invalid hostname")
    
    if hostname.lower() not in ALLOWED:
        raise ValueError("Domain not allowed")

    return target