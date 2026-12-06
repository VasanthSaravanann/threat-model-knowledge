import urllib.parse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    """
    Validates that the target is a well-formed HTTPS URL and 
    points to an allowed domain.
    """
    if not target:
        raise ValueError("Target URL cannot be empty")

    try:
        parsed = urllib.parse.urlparse(target)
    except ValueError:
        raise ValueError("Invalid URL format")

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS is allowed")

    hostname = parsed.hostname
    if not hostname:
        raise ValueError("URL must contain a valid hostname")

    # Prevent Open Redirects and Host Header attacks by strictly
    # matching the hostname against the ALLOWED list.
    if hostname.lower() not in ALLOWED:
        raise ValueError("Redirect target host is not allowed")

    return target