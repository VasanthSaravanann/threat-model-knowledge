from urllib.parse import urlsplit
ALLOWED = ["app.example.com", "docs.example.com"]
def safe_redirect(target):
    parts = urlsplit(target)
    if parts.scheme != "https":
        raise ValueError("scheme")
    host = parts.netloc.split("@")[0]
    if host not in ALLOWED:
        raise ValueError("host not allowed")
    return target
