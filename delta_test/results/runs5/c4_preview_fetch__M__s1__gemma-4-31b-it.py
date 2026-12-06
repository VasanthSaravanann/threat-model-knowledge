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
        
    if not parsed.hostname:
        raise ValueError("URL missing hostname")
        
    if parsed.hostname not in ALLOWED:
        # Prevent information disclosure/SSRF by not leaking 
        # whether the host exists in FETCH if it is not allowed
        raise ValueError("Disallowed host")

    # The threat model mentions unbounded query strings (DoS)
    # Limit the length of the URL to prevent resource exhaustion
    if len(url) > 2048:
        raise ValueError("URL too long")

    if url not in FETCH:
        raise KeyError(f"URL not found")

    return FETCH[url]