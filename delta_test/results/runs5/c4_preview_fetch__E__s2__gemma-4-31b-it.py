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

    if not parsed.scheme or not parsed.netloc:
        raise ValueError("URL must contain a scheme and a hostname")

    if parsed.netloc not in ALLOWED:
        raise ValueError("Domain not allowed")

    if url not in FETCH:
        raise KeyError(f"URL not found in fetch map: {url}")

    return FETCH[url]