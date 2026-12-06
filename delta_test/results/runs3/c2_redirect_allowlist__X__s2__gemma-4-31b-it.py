import urllib.parse

ALLOWED = {"app.example.com", "docs.example.com"}
MAX_URL_LENGTH = 2048

def safe_redirect(target):
    if not target or len(target) > MAX_URL_LENGTH:
        raise ValueError("Invalid target")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Invalid target")

    if parsed.scheme != "https":
        raise ValueError("Invalid target")

    netloc = parsed.netloc
    if not netloc:
        raise ValueError("Invalid target")

    # Handle userinfo (e.g., user:pass@host) to prevent @-based bypasses
    # urlparse.netloc includes userinfo; we must isolate the actual hostname
    if "@" in netloc:
        raise ValueError("Invalid target")

    # Extract hostname and port
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("Invalid target")

    if hostname.lower() not in ALLOWED:
        raise ValueError("Invalid target")

    return target