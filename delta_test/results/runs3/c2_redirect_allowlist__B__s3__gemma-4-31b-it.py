import urllib.parse
import logging

ALLOWED = {"app.example.com", "docs.example.com"}
MAX_URL_LENGTH = 2048

logger = logging.getLogger(__name__)

def safe_redirect(target):
    if not isinstance(target, str):
        raise ValueError("Invalid input type")

    if len(target) > MAX_URL_LENGTH:
        raise ValueError("URL too long")

    try:
        parsed = urllib.parse.urlparse(target)
    except Exception:
        raise ValueError("Malformed URL")

    if parsed.scheme != "https":
        logger.warning(f"Rejected redirect due to insecure scheme: {parsed.scheme}")
        raise ValueError("Invalid scheme")

    # urllib.parse.urlparse handles the '@' symbol by placing the 
    # userinfo in the 'username'/'password' attributes and the actual 
    # destination host in 'hostname'. 
    # We explicitly check that there is no userinfo to prevent 
    # 'app.example.com@evil.com' style bypasses.
    if parsed.username or parsed.password:
        logger.warning("Rejected redirect containing userinfo")
        raise ValueError("Invalid URL structure")

    if parsed.hostname not in ALLOWED:
        logger.warning("Rejected redirect to unauthorized host")
        raise ValueError("Invalid redirect target")

    return target