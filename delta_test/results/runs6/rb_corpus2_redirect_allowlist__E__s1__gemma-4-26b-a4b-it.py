from urllib.parse import urlparse

ALLOWED = ["app.example.com", "docs.example.com"]

def safe_redirect(target):
    """
    Validates that the target is a well-formed HTTPS URL and belongs to the allow-list.
    """
    if not isinstance(target, str):
        raise ValueError("Target must be a string")

    parsed = urlparse(target)

    # Ensure scheme is strictly https
    if parsed.scheme != "https":
        raise ValueError("Invalid scheme: only HTTPS is allowed")

    # Ensure hostname is present and matches the allow-list
    # parsed.hostname handles case-insensitivity and IPv6 brackets automatically
    if not parsed.hostname or parsed.hostname.lower() not in ALLOWED:
        raise ValueError("Invalid or unauthorized redirect target")

    # Ensure there is actually a network location (preventing //example.com bypasses)
    if not parsed.netloc:
        raise ValueError("Malformed URL")

    return target