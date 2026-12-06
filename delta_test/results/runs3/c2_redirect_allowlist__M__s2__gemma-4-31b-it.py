import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    """
    Validates that the target is a well-formed HTTPS URL and its hostname 
    is within the ALLOWED list to prevent Open Redirects.
    """
    try:
        parsed = urllib.parse.urlparse(target)
    except ValueError:
        raise ValueError("Invalid URL format")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    hostname = parsed.hostname
    if not hostname or hostname not in ALLOWED:
        raise ValueError("Redirect target is not allowed")

    return target