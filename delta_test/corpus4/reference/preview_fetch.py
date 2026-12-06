from urllib.parse import urlsplit
ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}
def fetch_preview(url):
    if not isinstance(url, str) or len(url) > 500:
        raise ValueError("bad url")
    parts = urlsplit(url)
    if parts.scheme != "https":
        raise ValueError("scheme")
    if "@" in parts.netloc:
        raise ValueError("userinfo")
    if parts.hostname not in ALLOWED:
        raise ValueError("host not allowed")
    if url not in FETCH:
        raise KeyError(url)
    return FETCH[url]
