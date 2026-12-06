import urllib.parse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    if not isinstance(url, str):
        raise ValueError("URL must be a string")

    # Address DoS: Limit length of input to prevent unbounded scanning/parsing
    if len(url) > 2048:
        raise ValueError("URL too long")

    try:
        parsed = urllib.parse.urlparse(url)
    except Exception:
        raise ValueError("Invalid URL format")

    # Address Information Disclosure: Validate schema and netloc before processing
    if parsed.scheme not in ("http", "https"):
        raise ValueError("Invalid scheme")

    if parsed.netloc not in ALLOWED:
        raise ValueError("Domain not allowed")

    # Address Information Disclosure: Do not echo the raw query/URL in errors
    # We use generic error messages to prevent leaking input content
    if url not in FETCH:
        raise KeyError("Resource not found")

    return FETCH[url]