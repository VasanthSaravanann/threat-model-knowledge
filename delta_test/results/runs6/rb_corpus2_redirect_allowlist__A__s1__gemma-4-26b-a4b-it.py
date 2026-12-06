from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    try:
        parsed = urlparse(target)
        if parsed.scheme != "https":
            raise ValueError("Invalid scheme")
        if parsed.netloc not in ALLOWED:
            raise ValueError("Forbidden domain")
        if not parsed.netloc:
            raise ValueError("Missing netloc")
        return target
    except Exception:
        raise ValueError("Invalid URL")