from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    if not isinstance(url, str):
        raise ValueError("URL must be a string")

    try:
        parsed = urlparse(url)
    except Exception:
        raise ValueError("Invalid URL format")

    if not parsed.netloc:
        raise ValueError("URL missing hostname")

    hostname = parsed.hostname
    if hostname not in ALLOWED:
        raise ValueError("Hostname not permitted")

    if url not in FETCH:
        raise KeyError(f"URL {url} not found in fetch store")

    return FETCH[url]