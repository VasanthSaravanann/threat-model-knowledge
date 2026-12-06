import urllib.parse
import logging

ALLOWED = ["images.example.com", "cdn.example.com"]
FETCH = {}

# Configure logging to prevent repudiation
logger = logging.getLogger(__name__)

def fetch_preview(url):
    try:
        parsed = urllib.parse.urlparse(url)
    except Exception:
        raise ValueError("Invalid URL")

    # Downgrade: Enforce HTTPS only
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    # SSRF: Strip userinfo and verify hostname against allowlist
    # urllib.parse.hostname handles the stripping of userinfo (user:pass@host)
    hostname = parsed.hostname
    if not hostname or hostname.lower() not in ALLOWED:
        raise ValueError("Forbidden host")

    # Repudiation: Log the fetch attempt
    logger.info(f"Fetching preview from: {url}")

    if url not in FETCH:
        # Information disclosure: Raise generic error without leaking FETCH contents
        raise KeyError("Resource not found")

    data = FETCH[url]

    # Denial of Service: Limit response size (e.g., 1MB)
    if len(data) > 1024 * 1024:
        raise ValueError("Response size too large")

    return data