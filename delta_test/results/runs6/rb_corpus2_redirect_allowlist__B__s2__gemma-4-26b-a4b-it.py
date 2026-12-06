import urllib.parse
import logging

ALLOWED = ["app.example.com", "docs.example.com"]
logger = logging.getLogger(__name__)

def safe_redirect(target):
    if not isinstance(target, str) or len(target) > 2048:
        raise ValueError("Invalid target")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Invalid URL format")

    if parsed.scheme != "https":
        raise ValueError("Insecure scheme")

    if not parsed.netloc:
        raise ValueError("Missing host")

    # urlparse handles the '@' logic correctly; 
    # parsed.netloc will be 'evil.com' if target is 'app.example.com@evil.com'
    if parsed.netloc not in ALLOWED:
        raise ValueError("Redirect not allowed")

    return target