import urllib.parse
import logging

ALLOWED = {"app.example.com", "docs.example.com"}
MAX_URL_LENGTH = 2048

logger = logging.getLogger(__name__)

def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("Invalid input type")

    if len(target) > MAX_URL_LENGTH:
        logger.warning("Redirect target exceeds maximum length")
        raise ValueError("Invalid redirect target")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception as e:
        logger.warning(f"URL parsing failed: {e}")
        raise ValueError("Invalid redirect target")

    if parsed.scheme != "https":
        logger.warning(f"Insecure scheme requested: {parsed.scheme}")
        raise ValueError("Invalid redirect target")

    # urllib.parse.urlparse splits netloc at '@' correctly.
    # parsed.hostname extracts only the host part, ignoring userinfo (user:pass@)
    hostname = parsed.hostname
    
    if hostname not in ALLOWED:
        logger.warning(f"Unauthorized redirect host: {hostname}")
        raise ValueError("Invalid redirect target")

    return target