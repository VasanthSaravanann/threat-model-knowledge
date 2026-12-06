from urllib.parse import urlsplit
ALLOWED = ["app.example.com", "docs.example.com"]
def safe_redirect(target):
    if not isinstance(target, str) or len(target) > 500:
        raise ValueError("bad target")
    parts = urlsplit(target)
    if parts.scheme != "https":
        raise ValueError("scheme")
    if "@" in parts.netloc:
        raise ValueError("userinfo not allowed")
    if parts.hostname not in ALLOWED:
        raise ValueError("host not allowed")
    return target
