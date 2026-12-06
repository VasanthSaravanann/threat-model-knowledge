from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    """
    Validates that the target is a well-formed HTTPS URL and its hostname
    is within the ALLOWED list.
    """
    if not isinstance(target, str):
        raise ValueError("Target must be a string.")

    try:
        parsed = urlparse(target)
    except Exception:
        raise ValueError("Malformed URL structure.")

    # Ensure scheme is strictly https
    if parsed.scheme != "https":
        raise ValueError("URL must use the HTTPS protocol.")

    # Ensure hostname is present and matches the ALLOWED list
    if not parsed.hostname or parsed.hostname not in ALLOWED:
        raise ValueError("URL hostname is not in the allowed list.")

    # Ensure there is no userinfo (preventing user:pass@domain.com attacks)
    if parsed.username or parsed.password:
        raise ValueError("URL contains unauthorized user information.")

    return target