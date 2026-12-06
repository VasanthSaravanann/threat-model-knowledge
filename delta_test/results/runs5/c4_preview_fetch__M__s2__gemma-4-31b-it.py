import urllib.parse

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

def fetch_preview(url):
    if not url:
        raise ValueError("URL cannot be empty")

    try:
        parsed = urllib.parse.urlparse(url)
    except Exception:
        raise ValueError("Invalid URL format")

    if not parsed.scheme or not parsed.netloc:
        raise ValueError("URL must contain scheme and network location")

    if parsed.netloc not in ALLOWED:
        # To prevent information disclosure via timing or specific error messages
        # and to mitigate potential SSRF/Enumeration, we treat unauthorized
        # domains as not found/invalid.
        raise ValueError("Unauthorized domain")

    # To prevent Denial of Service via unbounded query strings,
    # we enforce a strict limit on the length of the URL.
    if len(url) > 2048:
        raise ValueError("URL too long")

    if url not in FETCH:
        raise KeyError(f"URL not found in fetch store")

    return FETCH[url]