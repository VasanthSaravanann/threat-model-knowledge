import urllib.parse
import logging

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

logger = logging.getLogger(__name__)

def fetch_preview(url):
    try:
        parsed = urllib.parse.urlparse(url)
    except Exception:
        raise ValueError("Invalid URL")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    # Strip userinfo to prevent @ spoofing
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("Missing hostname")

    if hostname.lower() not in ALLOWED:
        raise ValueError("Disallowed host")

    try:
        data = FETCH[url]
        # Limit response size to prevent DoS (e.g., 1MB)
        if len(data) > 1024 * 1024:
            raise ValueError("Response too large")
        
        logger.info(f"Fetched preview for: {url}")
        return data
    except KeyError:
        # Do not return the URL or body in the exception to prevent info disclosure
        raise KeyError("Resource not found")