import urllib.parse
import logging

ALLOWED = ["app.example.com", "docs.example.com"]
logger = logging.getLogger(__name__)

def safe_redirect(target: str) -> str:
    if not isinstance(target, str) or len(target) > 2048:
        raise ValueError("Invalid target")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Invalid URL format")

    if parsed.scheme != "https":
        raise ValueError("Insecure protocol")

    if not parsed.netloc or "@" in parsed.netloc:
        raise ValueError("Invalid host")

    if parsed.hostname not in ALLOWED:
        raise ValueError("Redirect blocked")

    return target