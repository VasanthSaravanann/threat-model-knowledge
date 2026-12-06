import urllib.parse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    try:
        parsed = urllib.parse.urlparse(url)
    except Exception:
        raise ValueError("Invalid URL")

    if not parsed.scheme or parsed.scheme != "https":
        raise ValueError("Only HTTPS scheme is allowed")

    # Handle userinfo/authority bypass: netloc can contain user:pass@host
    # urlparse.hostname returns the actual host part, stripping userinfo
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL must contain a hostname")

    if hostname not in ALLOWED:
        raise ValueError("Disallowed host")

    if url not in FETCH:
        raise KeyError(f"URL not found in FETCH: {url}")

    data = FETCH[url]

    # Prevent unbounded response size (DoS)
    # In a real scenario, we would check Content-Length or stream with limits
    # Here, we simulate the constraint by checking the size of the bytes in FETCH
    MAX_SIZE = 10 * 1024 * 1024  # 10MB limit
    if len(data) > MAX_SIZE:
        raise ValueError("Response too large")

    return data