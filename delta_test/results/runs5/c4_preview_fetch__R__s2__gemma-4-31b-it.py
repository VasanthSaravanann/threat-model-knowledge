from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urlparse(url)
    except Exception:
        raise ValueError("Invalid URL")

    if parsed.scheme != "https":
        raise ValueError("Only https is allowed")

    if parsed.username or parsed.password:
        raise ValueError("Userinfo is not allowed")

    hostname = parsed.hostname
    if hostname not in ALLOWED:
        raise ValueError("Host not allowed")

    if url not in FETCH:
        raise KeyError(url)

    return FETCH[url]