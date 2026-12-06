from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    parsed = urlparse(target)
    if parsed.scheme != "https":
        raise ValueError("Target must use HTTPS scheme")
    if parsed.netloc not in ALLOWED:
        raise ValueError("Target domain is not in the allowlist")
    if not parsed.netloc:
        raise ValueError("Invalid URL structure")
    return target