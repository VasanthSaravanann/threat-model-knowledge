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
        logger.warning("Rejected redirect: Invalid scheme %s", parsed.scheme)
        raise ValueError("Invalid redirect target")

    # urllib.parse.urlparse handles the '@' symbol by putting everything 
    # before the '@' into the 'username'/'password' part of the netloc.
    # We must ensure the netloc does not contain userinfo to prevent spoofing.
    netloc = parsed.netloc
    if "@" in netloc:
        logger.warning("Rejected redirect: Userinfo detected in netloc %s", netloc)
        raise ValueError("Invalid redirect target")

    # Extract hostname to avoid port numbers or trailing dots bypassing the check
    hostname = parsed.hostname
    if hostname not in ALLOWED:
        logger.warning("Rejected redirect: Host %s not in allow-list", hostname)
        raise ValueError("Invalid redirect target")

    return target