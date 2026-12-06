import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    """
    Validates a post-login redirect target.
    Ensures the target is a well-formed HTTPS URL and belongs to an allowed host.
    """
    if not target:
        raise ValueError("Target URL cannot be empty")

    try:
        parsed = urllib.parse.urlparse(target)
    except ValueError:
        raise ValueError("Invalid URL format")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS redirects are allowed")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL must contain a valid hostname")

    if hostname.lower() not in ALLOWED:
        raise ValueError("Redirect target host is not authorized")

    return target