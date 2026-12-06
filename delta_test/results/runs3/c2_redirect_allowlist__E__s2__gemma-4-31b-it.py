import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    if not target or len(target) > 2048:
        raise ValueError("Invalid target URL")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Malformed URL")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL missing hostname")

    if hostname.lower() not in ALLOWED:
        raise ValueError("Domain not authorized")

    return target