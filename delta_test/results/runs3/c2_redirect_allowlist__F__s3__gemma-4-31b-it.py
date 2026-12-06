import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    if not target:
        raise ValueError("Target URL cannot be empty")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Invalid URL format")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL must contain a valid hostname")

    # Normalize hostname to prevent case-sensitivity bypasses
    hostname = hostname.lower()

    # Exact match against the allowed list to prevent suffix attacks (e.g., attacker-app.example.com)
    if hostname not in ALLOWED:
        raise ValueError("Redirect target is not authorized")

    return target