from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urlparse(url)
    except Exception:
        raise ValueError("Invalid URL")

    if not parsed.scheme or not parsed.netloc:
        raise ValueError("URL must contain scheme and netloc")

    if parsed.scheme != "https":
        raise ValueError("Only https is allowed")

    if parsed.username or parsed.password:
        raise ValueError("Authority userinfo is not accepted")

    if parsed.hostname != parsed.netloc or parsed.hostname not in ALLOWED:
        raise ValueError("URL host is not in allow-list or contains invalid formatting")

    if url not in FETCH:
        raise KeyError(f"URL {url} not found in FETCH")

    return FETCH[url]