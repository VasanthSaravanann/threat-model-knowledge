from urllib.parse import urlparse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urlparse(url)
        if not parsed.netloc:
            raise ValueError("Invalid URL")
    except Exception:
        raise ValueError("Invalid URL")

    if parsed.netloc not in ALLOWED:
        raise ValueError("Domain not allowed")

    if url not in FETCH:
        raise KeyError(f"URL {url} not found in FETCH")

    return FETCH[url]